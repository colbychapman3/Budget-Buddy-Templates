"""
Google Sheets Logger Module

This module handles logging sales and errors to Google Sheets.

Key Features:
- Logs successful sales with customer info, product details, and timestamp
- Logs errors with timestamp and error details
- Uses Google Sheets API with service account authentication
- Safe error handling (won't crash if Sheets is misconfigured)

IMPORTANT: You'll need:
1. A Google Cloud project
2. A service account with Sheets API enabled
3. Service account credentials (JSON key file)
4. Two Google Sheets (Sales Log and Error Log) shared with the service account
"""

import os
import json
from datetime import datetime
import tempfile

try:
    from google.oauth2 import service_account
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
    GOOGLE_AVAILABLE = True
except ImportError:
    print("⚠ Google API libraries not installed")
    print("  Run: pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client")
    GOOGLE_AVAILABLE = False

# =============================================================================
# CONFIGURATION
# =============================================================================

# These are read from environment variables
# The credentials should be the full JSON content (as a string)
GOOGLE_SHEETS_CREDENTIALS = os.environ.get('GOOGLE_SHEETS_CREDENTIALS', '')
SALES_LOG_SHEET_ID = os.environ.get('SALES_LOG_SHEET_ID', '')
ERROR_LOG_SHEET_ID = os.environ.get('ERROR_LOG_SHEET_ID', '')

# Google Sheets API scope (we only need to write to spreadsheets)
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']

# Cache for the Sheets API service (so we don't recreate it every time)
_sheets_service = None


# =============================================================================
# GOOGLE SHEETS SERVICE SETUP
# =============================================================================

def get_sheets_service():
    """
    Get the Google Sheets API service (or create it if not already created).
    
    This function:
    1. Checks if service is already created (cache)
    2. If not, creates it using the service account credentials
    3. Returns the service object (or None if there's an error)
    
    Returns:
        googleapiclient.discovery.Resource: Sheets API service, or None if error
    """
    global _sheets_service
    
    # If we already have a service, return it
    if _sheets_service:
        return _sheets_service
    
    # Check if Google API libraries are available
    if not GOOGLE_AVAILABLE:
        print("✗ Google API libraries not installed")
        return None
    
    # Check if credentials are configured
    if not GOOGLE_SHEETS_CREDENTIALS:
        print("✗ GOOGLE_SHEETS_CREDENTIALS not set")
        return None
    
    try:
        # Parse the credentials JSON
        # In Render, this is stored as an environment variable (the full JSON as a string)
        creds_dict = json.loads(GOOGLE_SHEETS_CREDENTIALS)
        
        # Create credentials object from the JSON
        credentials = service_account.Credentials.from_service_account_info(
            creds_dict,
            scopes=SCOPES
        )
        
        # Build the Sheets API service
        service = build('sheets', 'v4', credentials=credentials)
        
        # Cache it for future use
        _sheets_service = service
        
        return service
    
    except json.JSONDecodeError as e:
        print(f"✗ Failed to parse GOOGLE_SHEETS_CREDENTIALS as JSON: {e}")
        return None
    
    except Exception as e:
        print(f"✗ Failed to create Sheets service: {e}")
        return None


# =============================================================================
# APPEND ROW TO SHEET
# =============================================================================

def append_row_to_sheet(sheet_id, values):
    """
    Append a row to a Google Sheet.
    
    This is a helper function used by both log_sale() and log_error().
    
    Args:
        sheet_id (str): The Google Sheets ID (from the URL)
        values (list): List of values to append (one value per column)
    
    Returns:
        bool: True if successful, False otherwise
    """
    
    # Get the Sheets service
    service = get_sheets_service()
    
    if not service:
        print("✗ Cannot append row: Sheets service not available")
        return False
    
    if not sheet_id:
        print("✗ Cannot append row: Sheet ID not provided")
        return False
    
    try:
        # Prepare the data
        # Values should be a list of lists (each inner list is a row)
        body = {
            'values': [values]  # Wrap in another list to make it a single row
        }
        
        # Append to the sheet
        # We use 'A:Z' range which means "append to the end"
        # USER_ENTERED means Google Sheets will interpret the values (dates, numbers, formulas)
        result = service.spreadsheets().values().append(
            spreadsheetId=sheet_id,
            range='A:Z',  # Append to any column
            valueInputOption='USER_ENTERED',
            body=body
        ).execute()
        
        # Check if it worked
        updates = result.get('updates', {})
        updated_rows = updates.get('updatedRows', 0)
        
        if updated_rows > 0:
            return True
        else:
            print("⚠ Row appended but no rows updated?")
            return False
    
    except HttpError as e:
        print(f"✗ Google Sheets API error: {e}")
        print("  Check that:")
        print("  1. The Sheet ID is correct")
        print("  2. The service account has edit access to the sheet")
        print("  3. The Sheets API is enabled in Google Cloud Console")
        return False
    
    except Exception as e:
        print(f"✗ Failed to append row: {e}")
        return False


# =============================================================================
# LOG SALE
# =============================================================================

def log_sale(sale_data):
    """
    Log a successful sale to the Sales Log sheet.
    
    The Sales Log sheet should have these columns:
    A: Timestamp (UTC)
    B: Customer Email
    C: Product ID
    D: Product Name
    E: Price (USD)
    F: Stripe Payment ID
    G: Delivery Status
    
    Args:
        sale_data (dict): Dictionary with sale information
            - timestamp: ISO format timestamp
            - customer_email: Customer's email
            - product_id: Product ID (e.g., "monthly-budget-v1")
            - product_name: Display name of product
            - price_usd: Price paid
            - stripe_payment_id: Stripe payment intent ID
            - delivery_status: "delivered" or "failed"
    
    Returns:
        bool: True if logged successfully, False otherwise
    """
    
    if not SALES_LOG_SHEET_ID:
        print("⚠ SALES_LOG_SHEET_ID not configured (sale won't be logged)")
        return False
    
    print(f"  📊 Logging sale to Google Sheets...")
    print(f"     Sheet ID: {SALES_LOG_SHEET_ID[:20]}...")
    
    # Prepare the row data
    # Order must match the columns in your Google Sheet
    row_values = [
        sale_data.get('timestamp', datetime.utcnow().isoformat()),
        sale_data.get('customer_email', ''),
        sale_data.get('product_id', ''),
        sale_data.get('product_name', ''),
        sale_data.get('price_usd', 0),
        sale_data.get('stripe_payment_id', ''),
        sale_data.get('delivery_status', 'unknown')
    ]
    
    # Append to sheet
    success = append_row_to_sheet(SALES_LOG_SHEET_ID, row_values)
    
    if success:
        print("  ✓ Sale logged successfully")
    else:
        print("  ✗ Failed to log sale")
    
    return success


# =============================================================================
# LOG ERROR
# =============================================================================

def log_error(error_type, error_message):
    """
    Log an error to the Error Log sheet.
    
    The Error Log sheet should have these columns:
    A: Timestamp (UTC)
    B: Error Type (e.g., "webhook", "email_delivery", "sheets")
    C: Error Message
    
    Args:
        error_type (str): Type of error (webhook, email, sheets, etc.)
        error_message (str): Detailed error message
    
    Returns:
        bool: True if logged successfully, False otherwise
    """
    
    if not ERROR_LOG_SHEET_ID:
        print("⚠ ERROR_LOG_SHEET_ID not configured (error won't be logged)")
        return False
    
    print(f"  📊 Logging error to Google Sheets...")
    print(f"     Sheet ID: {ERROR_LOG_SHEET_ID[:20]}...")
    
    # Prepare the row data
    row_values = [
        datetime.utcnow().isoformat(),
        error_type,
        error_message
    ]
    
    # Append to sheet
    success = append_row_to_sheet(ERROR_LOG_SHEET_ID, row_values)
    
    if success:
        print("  ✓ Error logged successfully")
    else:
        print("  ✗ Failed to log error (how meta!)")
    
    return success


# =============================================================================
# INITIALIZE SHEETS (Optional helper)
# =============================================================================

def initialize_sheets():
    """
    Initialize Google Sheets with header rows.
    
    This is a helper function you can run once to set up your sheets with headers.
    You can run this manually or from a script.
    
    Note: You could also just manually add the headers in Google Sheets.
    """
    
    print("\n" + "="*80)
    print("INITIALIZING GOOGLE SHEETS")
    print("="*80 + "\n")
    
    # Sales Log headers
    sales_headers = [
        'Timestamp (UTC)',
        'Customer Email',
        'Product ID',
        'Product Name',
        'Price (USD)',
        'Stripe Payment ID',
        'Delivery Status'
    ]
    
    # Error Log headers
    error_headers = [
        'Timestamp (UTC)',
        'Error Type',
        'Error Message'
    ]
    
    # Add headers to Sales Log
    if SALES_LOG_SHEET_ID:
        print(f"Adding headers to Sales Log ({SALES_LOG_SHEET_ID})...")
        success = append_row_to_sheet(SALES_LOG_SHEET_ID, sales_headers)
        if success:
            print("✓ Sales Log headers added")
        else:
            print("✗ Failed to add Sales Log headers")
    else:
        print("⚠ SALES_LOG_SHEET_ID not set (skipping)")
    
    print()
    
    # Add headers to Error Log
    if ERROR_LOG_SHEET_ID:
        print(f"Adding headers to Error Log ({ERROR_LOG_SHEET_ID})...")
        success = append_row_to_sheet(ERROR_LOG_SHEET_ID, error_headers)
        if success:
            print("✓ Error Log headers added")
        else:
            print("✗ Failed to add Error Log headers")
    else:
        print("⚠ ERROR_LOG_SHEET_ID not set (skipping)")
    
    print("\n" + "="*80)
    print("DONE")
    print("="*80 + "\n")


# =============================================================================
# TEST FUNCTION
# =============================================================================

def test_logging():
    """
    Test function to verify Sheets logging is working.
    
    Run this manually to test your Google Sheets configuration:
    
    python sheets_logger.py
    """
    print("\n" + "="*80)
    print("GOOGLE SHEETS LOGGING TEST")
    print("="*80 + "\n")
    
    # Test sale logging
    print("Testing sale logging...")
    test_sale = {
        'timestamp': datetime.utcnow().isoformat(),
        'customer_email': 'test@example.com',
        'product_id': 'test-product-v1',
        'product_name': 'Test Product',
        'price_usd': 9.99,
        'stripe_payment_id': 'pi_TEST123456',
        'delivery_status': 'delivered'
    }
    
    sale_logged = log_sale(test_sale)
    
    if sale_logged:
        print("\n✅ Sale logging successful!")
    else:
        print("\n❌ Sale logging failed")
    
    print("\n" + "-"*80 + "\n")
    
    # Test error logging
    print("Testing error logging...")
    error_logged = log_error('test', 'This is a test error message')
    
    if error_logged:
        print("\n✅ Error logging successful!")
    else:
        print("\n❌ Error logging failed")
    
    print("\n" + "="*80)
    print("Check your Google Sheets to see if the test rows were added!")
    print("="*80 + "\n")


if __name__ == '__main__':
    # If this file is run directly, run the test function
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == 'init':
        # If 'init' argument provided, initialize sheets with headers
        initialize_sheets()
    else:
        # Otherwise run the test
        test_logging()
