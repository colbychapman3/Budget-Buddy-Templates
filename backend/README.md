# Budget Buddy Templates - Backend

This is the Flask backend that handles:
- **Stripe webhooks** (when someone buys a product)
- **Email delivery** (sending products to customers via SendGrid)
- **Sales logging** (recording sales in Google Sheets)
- **Health checks** (verify the system is working)

## Architecture

```
Stripe Payment Link
        ↓
    (Customer buys)
        ↓
Stripe sends webhook
        ↓
    /webhook endpoint
        ↓
    ├───> Send email (SendGrid)
    └───> Log sale (Google Sheets)
```

## Files

- **`app.py`** - Main Flask application with webhook and health check endpoints
- **`email_delivery.py`** - SendGrid integration for sending delivery emails
- **`sheets_logger.py`** - Google Sheets integration for logging sales and errors
- **`requirements.txt`** - Python dependencies
- **`Procfile`** - Tells Render how to start the server
- **`README.md`** - This file!

## Local Development

### Prerequisites

1. Python 3.9+ installed
2. pip (Python package manager)
3. All environment variables configured (see below)

### Setup

1. **Navigate to backend folder:**
   ```bash
   cd backend
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create .env file:**
   ```bash
   cp ../.env.example .env
   ```
   Then edit `.env` and fill in your API keys (see Environment Variables below)

5. **Run the app:**
   ```bash
   python app.py
   ```
   
   The server will start on `http://localhost:5000`

6. **Test the health check:**
   Open your browser to: `http://localhost:5000/health`
   
   You should see JSON showing the configuration status

### Testing Locally

**Test the health check:**
```bash
curl http://localhost:5000/health
```

**Test webhook (with fake data):**

You can't test the webhook locally without Stripe CLI or a tunneling service (ngrok).
See "Testing Webhooks Locally" section below.

**Test email delivery:**
```bash
python email_delivery.py
```

**Test Sheets logging:**
```bash
python sheets_logger.py
```

## Deployment to Render

Render is a free hosting platform (similar to Heroku) that's perfect for this project.

### Step 1: Create Render Account

1. Go to [render.com](https://render.com)
2. Sign up (free)
3. Connect your GitHub account

### Step 2: Create Web Service

1. Click "New +" → "Web Service"
2. Connect your GitHub repository
3. Configure:
   - **Name:** `budget-buddy-backend` (or whatever you want)
   - **Environment:** `Python 3`
   - **Region:** Choose closest to you
   - **Branch:** `main` (or whatever your main branch is)
   - **Root Directory:** `backend`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app --bind 0.0.0.0:$PORT`
   - **Plan:** Free

4. Click "Create Web Service"

### Step 3: Configure Environment Variables

In Render dashboard, go to your service → "Environment" tab.

Add these environment variables (click "Add Environment Variable" for each):

| Variable Name | Description | Where to Get It |
|--------------|-------------|----------------|
| `STRIPE_SECRET_KEY` | Stripe secret API key | Stripe Dashboard → Developers → API Keys |
| `STRIPE_WEBHOOK_SECRET` | Stripe webhook signing secret | Stripe Dashboard → Developers → Webhooks (see below) |
| `SENDGRID_API_KEY` | SendGrid API key | SendGrid Dashboard → Settings → API Keys |
| `GOOGLE_SHEETS_CREDENTIALS` | Service account JSON (as string) | Google Cloud Console (see below) |
| `SALES_LOG_SHEET_ID` | Google Sheets ID for sales log | From Google Sheets URL |
| `ERROR_LOG_SHEET_ID` | Google Sheets ID for error log | From Google Sheets URL |
| `FROM_EMAIL` | Email address to send from | Your verified SendGrid sender |
| `SUPPORT_EMAIL` | Support email address | Your support email |

**IMPORTANT:** For `GOOGLE_SHEETS_CREDENTIALS`, paste the entire JSON content as a single line.

### Step 4: Deploy

Render will automatically deploy when you push to GitHub!

Initial deploy takes 2-5 minutes. You can watch the logs in Render dashboard.

Once deployed, your backend will be available at:
```
https://your-service-name.onrender.com
```

## Environment Variables Setup Guide

### Stripe API Keys

1. Go to [Stripe Dashboard](https://dashboard.stripe.com)
2. Click "Developers" → "API keys"
3. Copy your "Secret key" (starts with `sk_test_` for test mode, `sk_live_` for production)
4. **IMPORTANT:** Use test mode keys while setting up! Switch to live mode only when ready for real customers

### Stripe Webhook Secret

1. Go to Stripe Dashboard → "Developers" → "Webhooks"
2. Click "Add endpoint"
3. Enter your Render URL + `/webhook`:
   ```
   https://your-service-name.onrender.com/webhook
   ```
4. Select events to listen for:
   - Check **`checkout.session.completed`**
5. Click "Add endpoint"
6. Click on your new endpoint
7. Click "Reveal" under "Signing secret"
8. Copy the secret (starts with `whsec_`)
9. Add to Render environment variables as `STRIPE_WEBHOOK_SECRET`

### SendGrid API Key

1. Go to [SendGrid](https://sendgrid.com)
2. Sign up (free tier: 100 emails/day)
3. Verify your sender email:
   - Settings → Sender Authentication
   - Verify a Single Sender
   - Add your email and verify it
4. Create API key:
   - Settings → API Keys
   - Create API Key
   - Name: "Budget Buddy Backend"
   - Permissions: "Full Access" (or "Mail Send" only)
   - Copy the key (starts with `SG.`)
   - **IMPORTANT:** Save it somewhere safe! You can't see it again
5. Add to Render as `SENDGRID_API_KEY`
6. Set `FROM_EMAIL` to the email you verified

### Google Sheets Credentials

1. **Create Google Cloud Project:**
   - Go to [Google Cloud Console](https://console.cloud.google.com)
   - Create new project: "Budget Buddy Backend"

2. **Enable Google Sheets API:**
   - In your project, go to "APIs & Services" → "Library"
   - Search for "Google Sheets API"
   - Click "Enable"

3. **Create Service Account:**
   - Go to "APIs & Services" → "Credentials"
   - Click "Create Credentials" → "Service Account"
   - Name: "budget-buddy-backend"
   - Click "Create and Continue"
   - Role: "Editor" (or just "Google Sheets API" → "Editor")
   - Click "Done"

4. **Create Service Account Key:**
   - Click on your service account email
   - Go to "Keys" tab
   - Click "Add Key" → "Create new key"
   - Choose "JSON"
   - Download the JSON file

5. **Add to Render:**
   - Open the downloaded JSON file
   - Copy the ENTIRE content
   - In Render, add as `GOOGLE_SHEETS_CREDENTIALS`
   - Paste the whole JSON as one line (Render handles this fine)

6. **Create and Share Google Sheets:**
   
   **Sales Log Sheet:**
   - Create new Google Sheet: "Budget Buddy - Sales Log"
   - Add headers in Row 1:
     - A1: `Timestamp (UTC)`
     - B1: `Customer Email`
     - C1: `Product ID`
     - D1: `Product Name`
     - E1: `Price (USD)`
     - F1: `Stripe Payment ID`
     - G1: `Delivery Status`
   - Share with service account email (from JSON: `client_email`)
     - Click "Share" button
     - Paste the service account email
     - Give "Editor" access
   - Copy Sheet ID from URL:
     ```
     https://docs.google.com/spreadsheets/d/{SHEET_ID}/edit
     ```
   - Add to Render as `SALES_LOG_SHEET_ID`
   
   **Error Log Sheet:**
   - Create new Google Sheet: "Budget Buddy - Error Log"
   - Add headers in Row 1:
     - A1: `Timestamp (UTC)`
     - B1: `Error Type`
     - C1: `Error Message`
   - Share with service account (same process)
   - Copy Sheet ID
   - Add to Render as `ERROR_LOG_SHEET_ID`

## Testing the Complete Flow

### Step 1: Verify Health Check

Visit: `https://your-service-name.onrender.com/health`

You should see:
```json
{
  "status": "healthy",
  "products_loaded": 5,
  "configuration": {
    "stripe_configured": true,
    "stripe_webhook_configured": true,
    "sendgrid_configured": true,
    "google_sheets_configured": true,
    "sales_log_configured": true,
    "error_log_configured": true
  }
}
```

If any are `false`, check that environment variable in Render.

### Step 2: Test Purchase Flow (Test Mode)

1. Make sure Stripe is in TEST mode
2. Use a Stripe test payment link (from your products)
3. Use test card: `4242 4242 4242 4242`
4. Complete the purchase
5. Check:
   - Email received? (Check spam folder)
   - Sale logged in Google Sheet?
   - Render logs show success?

### Step 3: Test Error Handling

Temporarily break something (like remove SendGrid key) and test again.
The sale should still complete, but error should be logged.

## Troubleshooting

### Webhook Not Receiving Events

**Symptoms:** Buy something, but nothing happens

**Check:**
1. Stripe webhook endpoint URL is correct
2. Webhook is enabled in Stripe dashboard
3. Selected `checkout.session.completed` event
4. Render service is running (check dashboard)
5. Check Render logs for errors
6. Check Stripe Dashboard → Developers → Webhooks → Your endpoint → Recent deliveries

**Common issues:**
- Render app sleeping (free tier sleeps after inactivity - first request wakes it)
- Wrong webhook URL (should end in `/webhook`)
- STRIPE_WEBHOOK_SECRET mismatch

### Email Not Received

**Symptoms:** Sale logged but no email

**Check:**
1. Check spam/junk folder
2. Verify SendGrid API key is correct
3. Verify FROM_EMAIL is verified in SendGrid
4. Check Render logs for email errors
5. Check SendGrid activity: Dashboard → Activity

**Common issues:**
- FROM_EMAIL not verified in SendGrid
- SendGrid API key incorrect
- SendGrid free tier limit reached (100/day)

### Not Logging to Google Sheets

**Symptoms:** Sale completes, email sent, but no row in sheets

**Check:**
1. Service account email has Editor access to both sheets
2. Sheet IDs are correct (from URL)
3. GOOGLE_SHEETS_CREDENTIALS is valid JSON
4. Google Sheets API is enabled in Cloud Console
5. Check Render logs for Sheets errors

**Common issues:**
- Service account not shared on sheets
- Wrong Sheet ID
- Malformed JSON credentials

### Render App Keeps Crashing

**Check:**
1. Render logs for Python errors
2. All required environment variables are set
3. requirements.txt installed successfully
4. Python version compatibility (should be 3.9+)

**Common issues:**
- Missing environment variable causes import error
- Typo in Procfile
- Dependency installation failed

### "Service Unavailable" or 503 Error

**Cause:** Health check returns 503 when not fully configured

**Solution:** Check `/health` endpoint to see which configuration is missing

## Logs

### Viewing Render Logs

1. Go to Render dashboard
2. Click on your service
3. Click "Logs" tab
4. Logs update in real-time

### What to Look For

**Successful purchase:**
```
🎉 NEW PURCHASE DETECTED!
📧 Customer: customer@example.com
💰 Amount: 9.99 USD
📦 Product: Monthly Budget Spreadsheet
📤 Sending delivery email...
✓ Delivery email sent successfully!
📊 Logging sale to Google Sheets...
✓ Sale logged to Google Sheets!
✅ PURCHASE PROCESSED SUCCESSFULLY!
```

**Error:**
```
✗ Failed to send email: [error details]
```

Errors are also logged to your Error Log sheet.

## Security Notes

1. **Never commit API keys to Git!**
   - Use environment variables only
   - The `.env` file should be in `.gitignore`

2. **Use test mode initially:**
   - Stripe test keys start with `sk_test_`
   - Test thoroughly before switching to live mode

3. **Webhook signature verification:**
   - Never disable this!
   - It prevents fake webhook requests

4. **Service account permissions:**
   - Only grant Editor access to specific sheets
   - Don't give broader access than needed

## Monitoring

### What to Check Regularly

1. **Google Sheets Sales Log:**
   - Are sales being recorded?
   - Any delivery failures?

2. **Google Sheets Error Log:**
   - Any errors appearing?
   - Patterns to fix?

3. **SendGrid Activity:**
   - Emails being delivered?
   - Any bounces or spam reports?

4. **Stripe Webhooks:**
   - Webhook delivery success rate
   - Any failed deliveries?

5. **Render Logs:**
   - Any errors or warnings?
   - App staying healthy?

### Setting Up Alerts (Optional)

You could set up:
- Email alert when Error Log gets new row (Google Sheets → Tools → Notification rules)
- Render health check monitoring
- SendGrid webhook for bounce notifications

## Scaling Considerations

**Current setup is fine for:**
- 0-100 sales per day
- Free Render tier
- SendGrid free tier (100 emails/day)

**If you outgrow free tier:**

1. **SendGrid:** Upgrade to Essentials ($19.95/mo for 50k emails)
2. **Render:** Upgrade to Starter ($7/mo for always-on service)
3. **Code changes:** None needed! Just upgrade the services

**If you get to 1000+ sales/day:**
- Consider Redis for caching
- Consider background job queue for emails
- Consider dedicated database instead of Google Sheets
- But honestly, if you get there, celebrate first! 🎉

## Need Help?

If you're stuck:

1. Check this README carefully
2. Check the main project README
3. Check Render logs
4. Check Stripe webhook delivery logs
5. Check Google Sheets sharing permissions
6. Test each component individually (email_delivery.py, sheets_logger.py)

## Development Tips

### Making Changes

1. Make changes locally
2. Test locally (if possible)
3. Commit and push to GitHub
4. Render auto-deploys
5. Check Render logs for issues
6. Test the live site

### Adding Features

When adding new features:

1. Add detailed comments (like existing code)
2. Update this README
3. Test thoroughly in test mode
4. Deploy and test in production
5. Monitor for a few days

### Code Style

This project values **clarity over cleverness**:
- Verbose variable names
- Detailed comments
- Simple logic
- Error handling
- Helpful print statements

When adding code, follow the same style! Future you will thank you. 🙏

---

**You've got this! This backend is designed to be simple, stable, and understandable. If something breaks, the logs and error sheets will tell you what went wrong. 💪**
