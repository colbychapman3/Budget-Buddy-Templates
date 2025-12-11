#!/usr/bin/env python3
"""
Stripe Product Sync Script

This script reads products from ../data/products.json and:
1. Creates/updates products in Stripe
2. Creates prices for each product
3. Creates payment links for easy selling
4. Updates products.json with Stripe IDs and payment link URLs

IMPORTANT: This script is designed to be simple and safe.
- It never deletes anything
- It can be run multiple times safely
- Use --dry-run first to preview changes
- It updates products.json automatically

USAGE:
  python sync_to_stripe.py --dry-run    # Preview what will happen
  python sync_to_stripe.py              # Actually create/update in Stripe

PREREQUISITES:
- Stripe account
- STRIPE_SECRET_KEY environment variable set
- products.json with complete product data
"""

import os
import sys
import json
import argparse
import stripe
from datetime import datetime

# =============================================================================
# CONFIGURATION
# =============================================================================

# Get Stripe API key from environment
# You can also use a .env file with python-dotenv
STRIPE_SECRET_KEY = os.environ.get('STRIPE_SECRET_KEY', '')

if STRIPE_SECRET_KEY:
    stripe.api_key = STRIPE_SECRET_KEY
else:
    print("✗ ERROR: STRIPE_SECRET_KEY environment variable not set!")
    print("")
    print("Please set it:")
    print("  export STRIPE_SECRET_KEY='sk_test_...'     # Mac/Linux")
    print("  set STRIPE_SECRET_KEY=sk_test_...          # Windows CMD")
    print("  $env:STRIPE_SECRET_KEY='sk_test_...'       # Windows PowerShell")
    print("")
    sys.exit(1)

# Paths
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
PRODUCTS_JSON_PATH = os.path.join(PROJECT_ROOT, 'data', 'products.json')

# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def load_products():
    """
    Load products from products.json.
    
    Returns:
        list: List of product dictionaries
    """
    try:
        with open(PRODUCTS_JSON_PATH, 'r') as f:
            products = json.load(f)
        print(f"✓ Loaded {len(products)} products from {PRODUCTS_JSON_PATH}")
        return products
    except FileNotFoundError:
        print(f"✗ ERROR: {PRODUCTS_JSON_PATH} not found!")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"✗ ERROR: products.json is not valid JSON: {e}")
        sys.exit(1)


def save_products(products):
    """
    Save updated products back to products.json.
    
    Args:
        products (list): List of product dictionaries
    """
    try:
        with open(PRODUCTS_JSON_PATH, 'w') as f:
            json.dump(products, f, indent=2)
        print(f"✓ Saved updated products to {PRODUCTS_JSON_PATH}")
    except Exception as e:
        print(f"✗ ERROR: Failed to save products.json: {e}")
        sys.exit(1)


def find_stripe_product_by_id(product_id):
    """
    Find a Stripe product by its metadata product_id.
    
    We store our product ID in Stripe's metadata so we can find it later.
    
    Args:
        product_id (str): Our internal product ID (e.g., "monthly-budget-v1")
    
    Returns:
        stripe.Product: Stripe product object, or None if not found
    """
    try:
        # Search for products with this metadata
        # Note: Stripe's search is eventually consistent, so newly created products
        # might not appear immediately in search results
        products = stripe.Product.list(limit=100)
        
        for product in products.data:
            if product.metadata.get('product_id') == product_id:
                return product
        
        return None
    
    except Exception as e:
        print(f"⚠ Error searching for product: {e}")
        return None


# =============================================================================
# STRIPE SYNC FUNCTIONS
# =============================================================================

def sync_product_to_stripe(product, dry_run=False):
    """
    Sync a single product to Stripe.
    
    This function:
    1. Checks if product already exists in Stripe (by stripe_product_id or metadata)
    2. Creates or updates the Stripe product
    3. Creates a price for the product
    4. Creates a payment link
    5. Returns updated product data with Stripe IDs
    
    Args:
        product (dict): Product dictionary from products.json
        dry_run (bool): If True, don't actually make changes
    
    Returns:
        dict: Updated product dictionary with Stripe IDs
    """
    
    print("\n" + "="*80)
    print(f"Product: {product['name']}")
    print(f"ID: {product['id']}")
    print(f"Price: ${product['price_usd']}")
    print("="*80)
    
    # =============================================================================
    # STEP 1: CREATE OR UPDATE STRIPE PRODUCT
    # =============================================================================
    
    stripe_product = None
    
    # Check if we already have a Stripe product ID
    if product.get('stripe_product_id'):
        print(f"\n🔍 Checking existing Stripe product: {product['stripe_product_id']}")
        
        try:
            # Try to retrieve the existing product
            stripe_product = stripe.Product.retrieve(product['stripe_product_id'])
            print("✓ Found existing Stripe product")
        
        except stripe.error.InvalidRequestError:
            # Product doesn't exist (maybe deleted in Stripe dashboard)
            print("⚠ Stripe product ID not found (might have been deleted)")
            print("  Will create a new product")
            stripe_product = None
    
    # If we don't have a product yet, try to find it by metadata
    if not stripe_product:
        print(f"\n🔍 Searching for product by metadata (product_id={product['id']})...")
        stripe_product = find_stripe_product_by_id(product['id'])
        
        if stripe_product:
            print(f"✓ Found existing product: {stripe_product.id}")
            # Update our products.json with this ID
            product['stripe_product_id'] = stripe_product.id
    
    # If still no product, create a new one
    if not stripe_product:
        print("\n🆕 Creating new Stripe product...")
        
        if dry_run:
            print("  [DRY RUN] Would create product:")
            print(f"    Name: {product['name']}")
            print(f"    Description: {product['description']}")
            print(f"    Metadata: product_id={product['id']}")
            
            # In dry run, use placeholder ID
            product['stripe_product_id'] = 'prod_PLACEHOLDER'
            stripe_product = None
        else:
            try:
                stripe_product = stripe.Product.create(
                    name=product['name'],
                    description=product['description'],
                    metadata={
                        'product_id': product['id'],
                        'category': product['category'],
                        'version': product['version']
                    }
                )
                
                print(f"✓ Created product: {stripe_product.id}")
                product['stripe_product_id'] = stripe_product.id
            
            except Exception as e:
                print(f"✗ Failed to create product: {e}")
                return product
    
    else:
        # Product exists - update it if needed
        print("\n🔄 Updating Stripe product...")
        
        if dry_run:
            print("  [DRY RUN] Would update product with latest name/description")
        else:
            try:
                stripe_product = stripe.Product.modify(
                    product['stripe_product_id'],
                    name=product['name'],
                    description=product['description'],
                    metadata={
                        'product_id': product['id'],
                        'category': product['category'],
                        'version': product['version']
                    }
                )
                print("✓ Updated product")
            
            except Exception as e:
                print(f"⚠ Failed to update product: {e}")
                # Continue anyway - we can still use the existing product
    
    # =============================================================================
    # STEP 2: CREATE PRICE
    # =============================================================================
    
    print("\n💰 Creating price...")
    
    # Convert price to cents (Stripe uses smallest currency unit)
    price_cents = int(product['price_usd'] * 100)
    
    # Check if we should create a new price
    # We create a new price if:
    # 1. No price ID exists yet
    # 2. Price has changed (Stripe doesn't allow editing prices)
    
    should_create_price = True
    
    if product.get('stripe_price_id'):
        print(f"  Checking existing price: {product['stripe_price_id']}")
        
        if not dry_run:
            try:
                existing_price = stripe.Price.retrieve(product['stripe_price_id'])
                
                # Check if price amount matches
                if existing_price.unit_amount == price_cents:
                    print(f"✓ Price is correct (${product['price_usd']})")
                    should_create_price = False
                else:
                    print(f"⚠ Price has changed (was ${existing_price.unit_amount/100}, now ${product['price_usd']})")
                    print("  Creating new price (Stripe doesn't allow editing prices)")
            
            except stripe.error.InvalidRequestError:
                print("⚠ Price not found (might have been deleted)")
    
    if should_create_price:
        if dry_run:
            print("  [DRY RUN] Would create price:")
            print(f"    Amount: ${product['price_usd']} ({price_cents} cents)")
            print(f"    Currency: USD")
            print(f"    Product: {product.get('stripe_product_id', 'PLACEHOLDER')}")
            
            product['stripe_price_id'] = 'price_PLACEHOLDER'
            stripe_price = None
        
        else:
            try:
                stripe_price = stripe.Price.create(
                    product=product['stripe_product_id'],
                    unit_amount=price_cents,
                    currency='usd',
                    metadata={
                        'product_id': product['id']
                    }
                )
                
                print(f"✓ Created price: {stripe_price.id} (${product['price_usd']})")
                product['stripe_price_id'] = stripe_price.id
            
            except Exception as e:
                print(f"✗ Failed to create price: {e}")
                return product
    
    # =============================================================================
    # STEP 3: CREATE PAYMENT LINK
    # =============================================================================
    
    print("\n🔗 Creating payment link...")
    
    # Check if we should create a new payment link
    # We create a new link if:
    # 1. No link exists
    # 2. Price has changed (link points to old price)
    
    should_create_link = True
    
    if product.get('stripe_payment_link') and not should_create_price:
        print(f"✓ Payment link exists and price unchanged")
        print(f"  {product['stripe_payment_link']}")
        should_create_link = False
    
    if should_create_link:
        if dry_run:
            print("  [DRY RUN] Would create payment link:")
            print(f"    Price: {product.get('stripe_price_id', 'PLACEHOLDER')}")
            print(f"    URL: https://buy.stripe.com/PLACEHOLDER")
            
            product['stripe_payment_link'] = 'https://buy.stripe.com/PLACEHOLDER'
        
        else:
            try:
                payment_link = stripe.PaymentLink.create(
                    line_items=[
                        {
                            'price': product['stripe_price_id'],
                            'quantity': 1
                        }
                    ],
                    metadata={
                        'product_id': product['id']
                    }
                )
                
                print(f"✓ Created payment link: {payment_link.url}")
                product['stripe_payment_link'] = payment_link.url
            
            except Exception as e:
                print(f"✗ Failed to create payment link: {e}")
                return product
    
    print("\n✅ Product sync complete!")
    
    return product


# =============================================================================
# MAIN FUNCTION
# =============================================================================

def main():
    """
    Main function to sync all products to Stripe.
    """
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description='Sync products from products.json to Stripe',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python sync_to_stripe.py --dry-run    # Preview changes without making them
  python sync_to_stripe.py              # Actually sync to Stripe

Notes:
  - Set STRIPE_SECRET_KEY environment variable before running
  - Use test keys (sk_test_...) while setting up
  - Switch to live keys (sk_live_...) only when ready for real customers
  - This script is safe to run multiple times
  - It never deletes anything in Stripe
        """
    )
    
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Preview what would be done without actually doing it'
    )
    
    args = parser.parse_args()
    
    # Print header
    print("\n" + "="*80)
    print("🔄 STRIPE PRODUCT SYNC")
    print("="*80)
    
    if args.dry_run:
        print("\n⚠️ DRY RUN MODE - No actual changes will be made")
        print("")
    
    # Check Stripe API key
    if STRIPE_SECRET_KEY.startswith('sk_test_'):
        print("✓ Using Stripe TEST mode (safe for testing)")
    elif STRIPE_SECRET_KEY.startswith('sk_live_'):
        print("⚠️ Using Stripe LIVE mode (real money!)")
        if not args.dry_run:
            response = input("\nAre you sure you want to sync to LIVE mode? (yes/no): ")
            if response.lower() != 'yes':
                print("\nCancelled.")
                sys.exit(0)
    else:
        print("⚠️ Unknown Stripe key format")
    
    print("")
    
    # Load products
    products = load_products()
    
    if not products:
        print("✗ No products to sync")
        sys.exit(1)
    
    # Filter to only active products
    active_products = [p for p in products if p.get('status') == 'active']
    
    print(f"\nFound {len(active_products)} active products to sync")
    print("")
    
    if not active_products:
        print("⚠️ No active products found (check 'status' field in products.json)")
        sys.exit(0)
    
    # Sync each product
    updated_products = []
    success_count = 0
    
    for i, product in enumerate(products, 1):
        if product.get('status') != 'active':
            # Keep inactive products as-is
            updated_products.append(product)
            continue
        
        print(f"\n[{i}/{len(active_products)}] Processing {product['name']}...")
        
        try:
            updated_product = sync_product_to_stripe(product, dry_run=args.dry_run)
            updated_products.append(updated_product)
            success_count += 1
        
        except Exception as e:
            print(f"\n✗ Unexpected error: {e}")
            import traceback
            traceback.print_exc()
            updated_products.append(product)  # Keep original
    
    # Save updated products
    if not args.dry_run:
        print("\n" + "="*80)
        print("💾 SAVING UPDATED PRODUCTS")
        print("="*80)
        save_products(updated_products)
    else:
        print("\n" + "="*80)
        print("💾 [DRY RUN] Would save updated products to products.json")
        print("="*80)
    
    # Print summary
    print("\n" + "="*80)
    print("🏁 SYNC COMPLETE")
    print("="*80)
    print(f"\nProducts processed: {len(active_products)}")
    print(f"Successfully synced: {success_count}")
    
    if args.dry_run:
        print("\n⚠️ This was a DRY RUN - no actual changes were made")
        print("Run without --dry-run to actually sync to Stripe")
    else:
        print("\n✅ All changes saved!")
        print("\nNext steps:")
        print("1. Check products.json for updated Stripe IDs")
        print("2. Copy products.json to docs/data/products.json (for storefront)")
        print("3. Test a purchase with a test card (4242 4242 4242 4242)")
        print("4. Check that webhook, email, and sheets logging all work")
    
    print("\n" + "="*80 + "\n")


if __name__ == '__main__':
    main()
