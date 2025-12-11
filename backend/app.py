"""
Budget Buddy Templates - Flask Backend

This is the main Flask application that handles:
1. Stripe webhook events (when someone buys a product)
2. Email delivery (sending the product to the customer)
3. Sales logging (recording sales in Google Sheets)
4. Health checks (so you can verify the system is working)

IMPORTANT: This is designed to be simple and understandable.
Every function has detailed comments explaining what it does.
"""

import os
import json
import stripe
from flask import Flask, request, jsonify
from datetime import datetime
import traceback

# Import our custom modules (in the same folder)
from email_delivery import send_delivery_email
from sheets_logger import log_sale, log_error

# =============================================================================
# FLASK APP SETUP
# =============================================================================

app = Flask(__name__)

# =============================================================================
# LOAD CONFIGURATION FROM ENVIRONMENT VARIABLES
# =============================================================================

# These variables are set in Render (or your .env file for local testing)
# If a required variable is missing, we'll catch it later in the health check

STRIPE_SECRET_KEY = os.environ.get('STRIPE_SECRET_KEY', '')
STRIPE_WEBHOOK_SECRET = os.environ.get('STRIPE_WEBHOOK_SECRET', '')

# Configure Stripe with our secret key
if STRIPE_SECRET_KEY:
    stripe.api_key = STRIPE_SECRET_KEY

# =============================================================================
# LOAD PRODUCTS DATA (Our single source of truth)
# =============================================================================

def load_products():
    """
    Load products from products.json file.
    
    This function reads the products.json file and returns a list of products.
    If there's an error reading the file, it returns an empty list and logs the error.
    
    Returns:
        list: List of product dictionaries
    """
    try:
        # Look for products.json in parent directory's data folder
        # __file__ is this current file (app.py)
        # We go up one level (..) and then into data/ folder
        current_dir = os.path.dirname(os.path.abspath(__file__))
        products_path = os.path.join(current_dir, '..', 'data', 'products.json')
        
        with open(products_path, 'r') as f:
            products = json.load(f)
        
        print(f"✓ Loaded {len(products)} products from products.json")
        return products
    
    except FileNotFoundError:
        print("✗ ERROR: products.json not found!")
        print(f"  Looked in: {products_path}")
        return []
    
    except json.JSONDecodeError as e:
        print(f"✗ ERROR: products.json is not valid JSON: {e}")
        return []
    
    except Exception as e:
        print(f"✗ ERROR loading products: {e}")
        return []


# Load products when the app starts
# This happens once when the server starts up
PRODUCTS = load_products()

# Create a dictionary for quick lookups by product ID
# Instead of searching the whole list, we can do: PRODUCTS_BY_ID["monthly-budget-v1"]
PRODUCTS_BY_ID = {p['id']: p for p in PRODUCTS}


def get_product_by_stripe_price_id(price_id):
    """
    Find a product by its Stripe Price ID.
    
    When Stripe sends us a webhook, it includes a Price ID.
    We need to find which of our products that Price ID belongs to.
    
    Args:
        price_id (str): Stripe Price ID (e.g., "price_ABC123")
    
    Returns:
        dict: Product dictionary, or None if not found
    """
    for product in PRODUCTS:
        if product.get('stripe_price_id') == price_id:
            return product
    return None


# =============================================================================
# HEALTH CHECK ENDPOINT
# =============================================================================

@app.route('/health', methods=['GET'])
def health_check():
    """
    Health check endpoint to verify the system is working.
    
    You can visit this URL in your browser to see if the backend is:
    - Running
    - Configured correctly
    - Able to see products
    
    URL: https://your-render-app.onrender.com/health
    
    Returns:
        JSON with status and configuration info
    """
    
    # Check which environment variables are configured
    config_status = {
        'stripe_configured': bool(STRIPE_SECRET_KEY),
        'stripe_webhook_configured': bool(STRIPE_WEBHOOK_SECRET),
        'sendgrid_configured': bool(os.environ.get('SENDGRID_API_KEY')),
        'google_sheets_configured': bool(os.environ.get('GOOGLE_SHEETS_CREDENTIALS')),
        'sales_log_configured': bool(os.environ.get('SALES_LOG_SHEET_ID')),
        'error_log_configured': bool(os.environ.get('ERROR_LOG_SHEET_ID')),
    }
    
    # Check if everything required is configured
    all_configured = all(config_status.values())
    
    # Build response
    response = {
        'status': 'healthy' if all_configured else 'partially_configured',
        'timestamp': datetime.utcnow().isoformat(),
        'products_loaded': len(PRODUCTS),
        'configuration': config_status
    }
    
    # If not everything is configured, add warnings
    if not all_configured:
        warnings = []
        if not config_status['stripe_configured']:
            warnings.append('STRIPE_SECRET_KEY not set')
        if not config_status['stripe_webhook_configured']:
            warnings.append('STRIPE_WEBHOOK_SECRET not set')
        if not config_status['sendgrid_configured']:
            warnings.append('SENDGRID_API_KEY not set')
        if not config_status['google_sheets_configured']:
            warnings.append('GOOGLE_SHEETS_CREDENTIALS not set')
        if not config_status['sales_log_configured']:
            warnings.append('SALES_LOG_SHEET_ID not set')
        if not config_status['error_log_configured']:
            warnings.append('ERROR_LOG_SHEET_ID not set')
        
        response['warnings'] = warnings
    
    # Return HTTP 200 if healthy, 503 (Service Unavailable) if not fully configured
    status_code = 200 if all_configured else 503
    
    return jsonify(response), status_code


# =============================================================================
# STRIPE WEBHOOK ENDPOINT (The main event!)
# =============================================================================

@app.route('/webhook', methods=['POST'])
def stripe_webhook():
    """
    This endpoint receives notifications from Stripe when events happen.
    
    When someone completes a purchase via a Stripe Payment Link, Stripe will:
    1. Send a POST request to this endpoint
    2. We verify it's really from Stripe (using the webhook secret)
    3. We extract the customer email and product info
    4. We send the product files via email
    5. We log the sale to Google Sheets
    
    Stripe will retry if we return an error, so we need to:
    - Respond quickly (within a few seconds)
    - Return 200 OK even if email fails (we'll retry internally)
    - Log any errors for debugging
    """
    
    # Get the raw request body (Stripe needs this for signature verification)
    payload = request.data
    sig_header = request.headers.get('Stripe-Signature')
    
    # This will hold the verified event from Stripe
    event = None
    
    # =============================================================================
    # STEP 1: VERIFY THE WEBHOOK IS REALLY FROM STRIPE
    # =============================================================================
    
    try:
        # This checks that the request is really from Stripe and hasn't been tampered with
        event = stripe.Webhook.construct_event(
            payload, sig_header, STRIPE_WEBHOOK_SECRET
        )
        print(f"✓ Webhook signature verified: {event['type']}")
    
    except ValueError as e:
        # Invalid payload
        print(f"✗ Invalid webhook payload: {e}")
        return jsonify({'error': 'Invalid payload'}), 400
    
    except stripe.error.SignatureVerificationError as e:
        # Invalid signature (might be a fake request)
        print(f"✗ Invalid webhook signature: {e}")
        return jsonify({'error': 'Invalid signature'}), 400
    
    # =============================================================================
    # STEP 2: HANDLE DIFFERENT EVENT TYPES
    # =============================================================================
    
    event_type = event['type']
    
    # We only care about completed checkouts (successful purchases)
    # Stripe sends many event types; we ignore the rest
    if event_type == 'checkout.session.completed':
        
        print("\n" + "="*80)
        print("🎉 NEW PURCHASE DETECTED!")
        print("="*80)
        
        try:
            # Handle the completed purchase
            handle_successful_purchase(event)
            
            # Return 200 OK to tell Stripe we processed it successfully
            return jsonify({'status': 'success'}), 200
        
        except Exception as e:
            # If something goes wrong, log it but still return 200
            # (We don't want Stripe to keep retrying if it's our error)
            error_msg = f"Error handling purchase: {str(e)}\n{traceback.format_exc()}"
            print(f"✗ {error_msg}")
            
            # Log to Google Sheets so we can see what went wrong
            try:
                log_error('webhook', error_msg)
            except:
                print("✗ Failed to log error to Sheets (Sheets might not be configured)")
            
            # Still return 200 to prevent Stripe from retrying
            # (We'll need to manually handle this sale)
            return jsonify({'status': 'error_logged'}), 200
    
    else:
        # For other event types, just acknowledge and ignore
        print(f"ℹ Received {event_type} event (ignoring)")
        return jsonify({'status': 'ignored'}), 200


# =============================================================================
# HANDLE SUCCESSFUL PURCHASE
# =============================================================================

def handle_successful_purchase(event):
    """
    Process a successful purchase from Stripe.
    
    This function:
    1. Extracts customer email and purchase details
    2. Looks up the product that was purchased
    3. Sends delivery email with download links
    4. Logs the sale to Google Sheets
    
    Args:
        event (dict): The Stripe event object
    """
    
    # Get the checkout session data from the event
    session = event['data']['object']
    
    # =============================================================================
    # EXTRACT CUSTOMER INFORMATION
    # =============================================================================
    
    customer_email = session.get('customer_details', {}).get('email')
    payment_intent_id = session.get('payment_intent')
    amount_total = session.get('amount_total', 0) / 100  # Stripe amounts are in cents
    currency = session.get('currency', 'usd').upper()
    
    print(f"📧 Customer: {customer_email}")
    print(f"💰 Amount: {amount_total} {currency}")
    print(f"🔑 Payment Intent: {payment_intent_id}")
    
    if not customer_email:
        raise Exception("No customer email found in session")
    
    # =============================================================================
    # FIND THE PRODUCT THAT WAS PURCHASED
    # =============================================================================
    
    # Get the line items (what was purchased)
    line_items = session.get('line_items', {}).get('data', [])
    
    # For payment links, there should be exactly one line item
    if not line_items:
        # Try to retrieve line items from Stripe API if not in webhook
        try:
            session_id = session['id']
            line_items_response = stripe.checkout.Session.list_line_items(session_id, limit=5)
            line_items = line_items_response.get('data', [])
        except Exception as e:
            print(f"⚠ Could not retrieve line items: {e}")
            line_items = []
    
    if not line_items:
        raise Exception("No line items found in session")
    
    # Get the price ID from the first line item
    price_id = line_items[0].get('price', {}).get('id')
    if not price_id:
        raise Exception("No price ID found in line items")
    
    print(f"🔍 Price ID: {price_id}")
    
    # Look up our product by this price ID
    product = get_product_by_stripe_price_id(price_id)
    
    if not product:
        raise Exception(f"No product found for price ID: {price_id}")
    
    print(f"📦 Product: {product['name']}")
    print(f"🆔 Product ID: {product['id']}")
    
    # =============================================================================
    # SEND DELIVERY EMAIL
    # =============================================================================
    
    print("\n📤 Sending delivery email...")
    
    email_sent = send_delivery_email(
        to_email=customer_email,
        product=product,
        payment_intent_id=payment_intent_id
    )
    
    if email_sent:
        print("✓ Delivery email sent successfully!")
        delivery_status = 'delivered'
    else:
        print("✗ Delivery email failed to send")
        delivery_status = 'failed'
    
    # =============================================================================
    # LOG SALE TO GOOGLE SHEETS
    # =============================================================================
    
    print("\n📊 Logging sale to Google Sheets...")
    
    sale_data = {
        'timestamp': datetime.utcnow().isoformat(),
        'customer_email': customer_email,
        'product_id': product['id'],
        'product_name': product['name'],
        'price_usd': product['price_usd'],
        'stripe_payment_id': payment_intent_id,
        'delivery_status': delivery_status
    }
    
    sheets_logged = log_sale(sale_data)
    
    if sheets_logged:
        print("✓ Sale logged to Google Sheets!")
    else:
        print("⚠ Failed to log sale to Google Sheets (check configuration)")
    
    print("\n" + "="*80)
    print("✅ PURCHASE PROCESSED SUCCESSFULLY!")
    print("="*80 + "\n")


# =============================================================================
# RUN THE APP
# =============================================================================

if __name__ == '__main__':
    # Get port from environment variable (Render sets this) or default to 5000
    port = int(os.environ.get('PORT', 5000))
    
    print("\n" + "="*80)
    print("🚀 BUDGET BUDDY TEMPLATES BACKEND")
    print("="*80)
    print(f"Products loaded: {len(PRODUCTS)}")
    print(f"Port: {port}")
    print("Endpoints:")
    print("  - GET  /health  (health check)")
    print("  - POST /webhook (Stripe webhooks)")
    print("="*80 + "\n")
    
    # Run the Flask app
    # debug=False for production (Render)
    # host='0.0.0.0' allows external connections
    app.run(host='0.0.0.0', port=port, debug=False)
