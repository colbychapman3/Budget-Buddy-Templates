"""
Email Delivery Module

This module handles sending delivery emails to customers using SendGrid.

Key Features:
- Sends product download links via email
- Includes clear instructions on how to use the product
- Retries up to 3 times if SendGrid API fails
- Detailed logging so you can debug issues

IMPORTANT: You'll need a SendGrid account and API key.
Free tier allows 100 emails/day which is perfect for starting out.
"""

import os
import time
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail, Email, To, Content
from sheets_logger import log_error

# =============================================================================
# CONFIGURATION
# =============================================================================

SENDGRID_API_KEY = os.environ.get('SENDGRID_API_KEY', '')
FROM_EMAIL = os.environ.get('FROM_EMAIL', 'noreply@budgetbuddytemplates.com')
SUPPORT_EMAIL = os.environ.get('SUPPORT_EMAIL', 'support@budgetbuddytemplates.com')

# Retry configuration
MAX_RETRIES = 3  # Try up to 3 times
RETRY_DELAY = 2  # Wait 2 seconds between retries

# =============================================================================
# EMAIL SENDING FUNCTION
# =============================================================================

def send_delivery_email(to_email, product, payment_intent_id):
    """
    Send a delivery email with product download links.
    
    This function:
    1. Creates a nice HTML email with product links
    2. Attempts to send via SendGrid
    3. Retries up to 3 times if it fails
    4. Logs any errors
    
    Args:
        to_email (str): Customer's email address
        product (dict): Product dictionary from products.json
        payment_intent_id (str): Stripe payment ID (for reference)
    
    Returns:
        bool: True if email sent successfully, False otherwise
    """
    
    # Check if SendGrid is configured
    if not SENDGRID_API_KEY:
        print("✗ SendGrid API key not configured (set SENDGRID_API_KEY)")
        return False
    
    # =============================================================================
    # BUILD THE EMAIL CONTENT
    # =============================================================================
    
    subject = f"Your {product['name']} is Ready! 📊"
    
    # Build the download links HTML
    files_html = ""
    for file_obj in product.get('files', []):
        file_name = file_obj.get('name', 'Download')
        file_url = file_obj.get('share_url', '#')
        
        files_html += f"""
        <div style="margin: 15px 0;">
            <a href="{file_url}" 
               style="display: inline-block; 
                      background-color: #2563eb; 
                      color: white; 
                      padding: 12px 24px; 
                      text-decoration: none; 
                      border-radius: 5px;
                      font-weight: bold;">
                📥 Download: {file_name}
            </a>
        </div>
        """
    
    # Build the full HTML email
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
    </head>
    <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px;">
        
        <!-- Header -->
        <div style="background: linear-gradient(135deg, #2563eb 0%, #059669 100%); 
                    color: white; 
                    padding: 30px; 
                    text-align: center; 
                    border-radius: 10px 10px 0 0;">
            <h1 style="margin: 0; font-size: 28px;">🎉 Thank You for Your Purchase!</h1>
        </div>
        
        <!-- Main Content -->
        <div style="background-color: #f9fafb; 
                    padding: 30px; 
                    border-radius: 0 0 10px 10px; 
                    box-shadow: 0 2px 4px rgba(0,0,0,0.1);">
            
            <p style="font-size: 18px; color: #1f2937;">
                Hi there! 👋
            </p>
            
            <p style="font-size: 16px; color: #4b5563;">
                Your <strong>{product['name']}</strong> is ready to download. 
                Click the button below to access your Google Sheets template:
            </p>
            
            <!-- Download Buttons -->
            <div style="margin: 30px 0; text-align: center;">
                {files_html}
            </div>
            
            <!-- Instructions -->
            <div style="background-color: #eff6ff; 
                        border-left: 4px solid #2563eb; 
                        padding: 15px; 
                        margin: 20px 0;">
                <h3 style="margin-top: 0; color: #1e40af;">📋 How to Use Your Template:</h3>
                <ol style="color: #1f2937; margin: 10px 0;">
                    <li>Click the download link above</li>
                    <li>Click <strong>File → Make a Copy</strong> to save it to your Google Drive</li>
                    <li>The template includes detailed instructions - check the "Instructions" tab</li>
                    <li>Start customizing it with your own data!</li>
                </ol>
            </div>
            
            <!-- Tips Section -->
            <div style="background-color: #f0fdf4; 
                        border-left: 4px solid: #059669; 
                        padding: 15px; 
                        margin: 20px 0;">
                <h3 style="margin-top: 0; color: #047857;">💡 Pro Tips:</h3>
                <ul style="color: #1f2937; margin: 10px 0;">
                    <li>Make a backup copy before making major changes</li>
                    <li>Read the Instructions tab for detailed guidance</li>
                    <li>Update regularly for best results (weekly or monthly)</li>
                </ul>
            </div>
            
            <!-- Support Section -->
            <div style="margin-top: 30px; 
                        padding-top: 20px; 
                        border-top: 2px solid #e5e7eb; 
                        text-align: center;">
                <p style="color: #6b7280; font-size: 14px;">
                    Questions or issues? We're here to help!<br>
                    Email us at: <a href="mailto:{SUPPORT_EMAIL}" 
                                     style="color: #2563eb; text-decoration: none;">{SUPPORT_EMAIL}</a>
                </p>
                
                <p style="color: #9ca3af; font-size: 12px; margin-top: 20px;">
                    Transaction ID: {payment_intent_id}<br>
                    This email was sent because you purchased from Budget Buddy Templates.<br>
                    Please save this email for your records.
                </p>
            </div>
            
        </div>
        
        <!-- Footer -->
        <div style="text-align: center; 
                    margin-top: 20px; 
                    color: #9ca3af; 
                    font-size: 12px;">
            <p>
                © 2024 Budget Buddy Templates. All rights reserved.<br>
                You're receiving this email because you made a purchase.
            </p>
        </div>
        
    </body>
    </html>
    """
    
    # Also create a plain text version (some email clients prefer this)
    text_content = f"""
    Thank You for Your Purchase!
    
    Hi there!
    
    Your {product['name']} is ready to download.
    
    Download Links:
    {chr(10).join([f"- {f.get('name')}: {f.get('share_url')}" for f in product.get('files', [])])}
    
    How to Use Your Template:
    1. Click the download link above
    2. Click File → Make a Copy to save it to your Google Drive
    3. The template includes detailed instructions - check the "Instructions" tab
    4. Start customizing it with your own data!
    
    Pro Tips:
    - Make a backup copy before making major changes
    - Read the Instructions tab for detailed guidance
    - Update regularly for best results (weekly or monthly)
    
    Questions or issues? Email us at: {SUPPORT_EMAIL}
    
    Transaction ID: {payment_intent_id}
    
    © 2024 Budget Buddy Templates
    """
    
    # =============================================================================
    # SEND THE EMAIL (WITH RETRIES)
    # =============================================================================
    
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            print(f"  📧 Attempt {attempt}/{MAX_RETRIES}: Sending email to {to_email}...")
            
            # Create the email message
            message = Mail(
                from_email=Email(FROM_EMAIL),
                to_emails=To(to_email),
                subject=subject,
                plain_text_content=Content("text/plain", text_content),
                html_content=Content("text/html", html_content)
            )
            
            # Send via SendGrid
            sg = SendGridAPIClient(SENDGRID_API_KEY)
            response = sg.send(message)
            
            # Check if it was successful
            if response.status_code in [200, 201, 202]:
                print(f"  ✓ Email sent successfully! (Status: {response.status_code})")
                return True
            else:
                print(f"  ⚠ Unexpected status code: {response.status_code}")
                print(f"  Response: {response.body}")
        
        except Exception as e:
            print(f"  ✗ Attempt {attempt} failed: {str(e)}")
            
            # If this is not the last attempt, wait before retrying
            if attempt < MAX_RETRIES:
                print(f"  ⏳ Waiting {RETRY_DELAY} seconds before retry...")
                time.sleep(RETRY_DELAY)
            else:
                # Last attempt failed - log the error
                print(f"  ✗ All {MAX_RETRIES} attempts failed")
                error_msg = f"Failed to send email to {to_email} after {MAX_RETRIES} attempts: {str(e)}"
                try:
                    log_error('email_delivery', error_msg)
                except:
                    print("  ✗ Also failed to log error to Sheets")
    
    # If we get here, all attempts failed
    return False


# =============================================================================
# TEST FUNCTION (for manual testing)
# =============================================================================

def test_email():
    """
    Test function to send a sample email.
    
    You can run this manually to test your SendGrid configuration:
    
    python email_delivery.py
    
    Make sure to set the SENDGRID_API_KEY environment variable first!
    """
    print("\n" + "="*80)
    print("EMAIL DELIVERY TEST")
    print("="*80 + "\n")
    
    # Sample product data (using our monthly budget as example)
    test_product = {
        'name': 'Monthly Budget Spreadsheet',
        'files': [
            {
                'name': 'Monthly Budget Spreadsheet.xlsx',
                'share_url': 'https://docs.google.com/spreadsheets/d/SAMPLE_ID/edit'
            }
        ]
    }
    
    test_email_address = input("Enter test email address: ")
    
    if not test_email_address:
        print("No email provided. Exiting.")
        return
    
    print(f"\nSending test email to: {test_email_address}")
    
    success = send_delivery_email(
        to_email=test_email_address,
        product=test_product,
        payment_intent_id='TEST_PAYMENT_ID_12345'
    )
    
    if success:
        print("\n✅ Test email sent successfully!")
        print("Check your inbox (and spam folder just in case)")
    else:
        print("\n❌ Test email failed to send")
        print("Check the error messages above for details")


if __name__ == '__main__':
    # If this file is run directly, run the test function
    test_email()
