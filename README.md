# Budget Buddy Templates - Complete MVP

> **A bulletproof digital product business selling Google Sheets budgeting templates**

This is a complete, production-ready system for selling digital products (Google Sheets templates) with:
- ✅ Static storefront (GitHub Pages)
- ✅ Stripe payment processing
- ✅ Automated email delivery
- ✅ Sales logging to Google Sheets
- ✅ 5 ready-to-sell budgeting templates

## 📋 Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Quick Start](#quick-start)
- [Detailed Setup](#detailed-setup)
- [Testing](#testing)
- [Going Live](#going-live)
- [Troubleshooting](#troubleshooting)
- [FAQ](#faq)

## 🎯 Overview

**Budget Buddy Templates** is a digital product business selling Google Sheets budgeting templates.

**Revenue Model:** One-time purchases (no subscription)  
**Target:** $300+/month with <$10/month costs  
**Tech Stack:** Static site + serverless backend (all free tier!)

### What's Included

1. **5 Product Specifications** (`/specs`)
   - Monthly Budget Spreadsheet
   - Debt Payoff Calculator
   - Emergency Fund Tracker
   - Annual Expense Planner
   - Net Worth Dashboard

2. **Product Catalog** (`/data`)
   - Single source of truth: `products.json`
   - Comprehensive documentation

3. **Flask Backend** (`/backend`)
   - Stripe webhook handler
   - SendGrid email delivery
   - Google Sheets logging
   - Health check endpoint

4. **Stripe Sync Script** (`/scripts`)
   - Creates products in Stripe
   - Creates prices and payment links
   - Updates products.json automatically

5. **Static Storefront** (`/docs`)
   - Homepage with product grid
   - 5 product detail pages
   - Mobile-responsive design
   - GA4 ready

## 🏗️ Architecture

```
┌─────────────────┐
│   GitHub Pages  │ (Storefront)
│  Static HTML/JS │
└────────┬────────┘
         │
         │ (Customer clicks Buy Now)
         ▼
┌─────────────────┐
│ Stripe Payment  │ (Payment processing)
│  Payment Links  │
└────────┬────────┘
         │
         │ (Webhook: checkout.session.completed)
         ▼
┌─────────────────┐
│  Render (Free)  │ (Backend)
│  Flask Backend  │
└────────┬────────┘
         │
         ├──▶ SendGrid ──▶ 📧 Customer Email (with download links)
         │
         └──▶ Google Sheets ──▶ 📊 Sales Log + Error Log
```

### Data Flow

1. **Customer visits** `your-username.github.io/budget-buddy-templates`
2. **Browses products** loaded from `products.json`
3. **Clicks "Buy Now"** → redirects to Stripe Payment Link
4. **Completes purchase** on Stripe's secure checkout
5. **Stripe sends webhook** to `your-backend.onrender.com/webhook`
6. **Backend processes:**
   - Verifies webhook signature
   - Looks up product details
   - Sends delivery email (with retry logic)
   - Logs sale to Google Sheets
7. **Customer receives email** with download links
8. **Customer accesses template** via Google Sheets link

## 📁 Project Structure

```
budget-buddy-templates/
├── backend/                 # Flask backend (deploy to Render)
│   ├── app.py              # Main Flask app
│   ├── email_delivery.py   # SendGrid integration
│   ├── sheets_logger.py    # Google Sheets logging
│   ├── requirements.txt    # Python dependencies
│   ├── Procfile            # Render deployment config
│   └── README.md           # Backend documentation
│
├── data/                   # Product data (single source of truth)
│   ├── products.json       # All product metadata
│   └── README.md           # Product management guide
│
├── docs/                   # Static storefront (GitHub Pages)
│   ├── index.html          # Homepage
│   ├── products/           # Product detail pages
│   │   ├── monthly-budget-spreadsheet.html
│   │   ├── debt-payoff-calculator.html
│   │   ├── emergency-fund-tracker.html
│   │   ├── annual-expense-planner.html
│   │   └── net-worth-dashboard.html
│   ├── assets/
│   │   ├── css/styles.css  # All styles
│   │   └── js/products.js  # Product loading logic
│   └── data/
│       └── products.json   # Copy of products.json (for storefront)
│
├── scripts/                # Utility scripts
│   ├── sync_to_stripe.py   # Sync products to Stripe
│   └── README.md           # Script documentation
│
├── specs/                  # Product specifications
│   ├── monthly-budget-spreadsheet.md
│   ├── debt-payoff-calculator.md
│   ├── emergency-fund-tracker.md
│   ├── annual-expense-planner.md
│   └── net-worth-dashboard.md
│
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore file
└── README.md               # This file!
```

## 🚀 Quick Start

### Prerequisites

- GitHub account (for hosting)
- Stripe account (for payments)
- SendGrid account (for email)
- Google Cloud account (for Sheets API)
- Render account (for backend)

### 5-Minute Setup (Overview)

1. **Clone this repo**
2. **Set up Stripe** (get API keys)
3. **Run sync script** (create products in Stripe)
4. **Deploy backend** (to Render)
5. **Configure webhook** (in Stripe dashboard)
6. **Enable GitHub Pages** (publish storefront)
7. **Test purchase** (with test card)

Detailed instructions below! 👇

## 📖 Detailed Setup

### Step 1: Stripe Configuration

**1.1 Create Stripe Account**
- Go to [stripe.com](https://stripe.com)
- Sign up (free)
- Complete business profile

**1.2 Get API Keys**
- Dashboard → Developers → API Keys
- Copy "Secret key" (starts with `sk_test_`)
- **IMPORTANT:** Keep in TEST mode while setting up!

**1.3 Set Environment Variable**
```bash
# Mac/Linux
export STRIPE_SECRET_KEY='sk_test_YOUR_KEY_HERE'

# Windows CMD
set STRIPE_SECRET_KEY=sk_test_YOUR_KEY_HERE

# Windows PowerShell
$env:STRIPE_SECRET_KEY='sk_test_YOUR_KEY_HERE'
```

### Step 2: Sync Products to Stripe

**2.1 Install Dependencies**
```bash
cd scripts
pip install stripe python-dotenv
```

**2.2 Run Sync Script (Dry Run)**
```bash
python sync_to_stripe.py --dry-run
```

Review the output to see what will be created.

**2.3 Run Sync Script (Actual)**
```bash
python sync_to_stripe.py
```

This will:
- Create 5 products in Stripe
- Create prices for each
- Generate payment links
- Update `data/products.json` with Stripe IDs

**2.4 Verify**
- Check Stripe Dashboard → Products
- Should see all 5 products listed
- Check `data/products.json` for populated Stripe fields

### Step 3: SendGrid Configuration

**3.1 Create Account**
- Go to [sendgrid.com](https://sendgrid.com)
- Sign up (free tier: 100 emails/day)

**3.2 Verify Sender**
- Settings → Sender Authentication
- Verify a Single Sender
- Use your email address
- Complete verification (check email)

**3.3 Create API Key**
- Settings → API Keys
- Create API Key
- Name: "Budget Buddy Backend"
- Permissions: "Full Access" (or "Mail Send" only)
- **IMPORTANT:** Save the key somewhere safe!

### Step 4: Google Sheets Configuration

**4.1 Create Google Cloud Project**
- Go to [console.cloud.google.com](https://console.cloud.google.com)
- Create new project: "Budget Buddy Backend"

**4.2 Enable Sheets API**
- APIs & Services → Library
- Search "Google Sheets API"
- Click Enable

**4.3 Create Service Account**
- APIs & Services → Credentials
- Create Credentials → Service Account
- Name: "budget-buddy-backend"
- Role: "Editor"

**4.4 Create Service Account Key**
- Click on service account email
- Keys tab → Add Key → Create new key
- Choose JSON → Download file

**4.5 Create Google Sheets**

**Sales Log Sheet:**
1. Create new Google Sheet
2. Name it: "Budget Buddy - Sales Log"
3. Add headers in Row 1:
   - A1: `Timestamp (UTC)`
   - B1: `Customer Email`
   - C1: `Product ID`
   - D1: `Product Name`
   - E1: `Price (USD)`
   - F1: `Stripe Payment ID`
   - G1: `Delivery Status`
4. Share with service account email (from JSON: `client_email`)
   - Give "Editor" access
5. Copy Sheet ID from URL: `docs.google.com/spreadsheets/d/{SHEET_ID}/edit`

**Error Log Sheet:**
1. Create new Google Sheet
2. Name it: "Budget Buddy - Error Log"
3. Add headers in Row 1:
   - A1: `Timestamp (UTC)`
   - B1: `Error Type`
   - C1: `Error Message`
4. Share with service account (Editor access)
5. Copy Sheet ID from URL

### Step 5: Deploy Backend to Render

**5.1 Create Render Account**
- Go to [render.com](https://render.com)
- Sign up (free)
- Connect GitHub account

**5.2 Push Code to GitHub**
```bash
git init
git add .
git commit -m "Initial commit: Budget Buddy Templates MVP"
git remote add origin YOUR_GITHUB_REPO_URL
git push -u origin main
```

**5.3 Create Web Service**
- Render Dashboard → New → Web Service
- Connect your GitHub repo
- Configure:
  - **Name:** `budget-buddy-backend`
  - **Environment:** `Python 3`
  - **Root Directory:** `backend`
  - **Build Command:** `pip install -r requirements.txt`
  - **Start Command:** `gunicorn app:app --bind 0.0.0.0:$PORT`
  - **Plan:** Free

**5.4 Add Environment Variables**

In Render dashboard (Environment tab), add:

| Variable | Value | Where to Get |
|----------|-------|--------------|
| `STRIPE_SECRET_KEY` | `sk_test_...` | Stripe Dashboard → API Keys |
| `STRIPE_WEBHOOK_SECRET` | (leave empty for now) | Configure after webhook setup |
| `SENDGRID_API_KEY` | `SG.xxx` | SendGrid → API Keys |
| `GOOGLE_SHEETS_CREDENTIALS` | Entire JSON | Service account JSON file |
| `SALES_LOG_SHEET_ID` | Sheet ID | From Google Sheets URL |
| `ERROR_LOG_SHEET_ID` | Sheet ID | From Google Sheets URL |
| `FROM_EMAIL` | Your verified email | Your SendGrid sender |
| `SUPPORT_EMAIL` | Your support email | Your email |

**5.5 Deploy**
- Click "Create Web Service"
- Wait for deployment (2-5 minutes)
- Your backend will be at: `https://budget-buddy-backend.onrender.com`

**5.6 Test Health Check**
- Visit: `https://your-service.onrender.com/health`
- Should see JSON with configuration status
- All should be `true` except `stripe_webhook_configured`

### Step 6: Configure Stripe Webhook

**6.1 Add Webhook Endpoint**
- Stripe Dashboard → Developers → Webhooks
- Add endpoint
- URL: `https://your-service.onrender.com/webhook`
- Events: Select `checkout.session.completed`

**6.2 Get Webhook Secret**
- Click on your new endpoint
- Click "Reveal" under "Signing secret"
- Copy the secret (starts with `whsec_`)

**6.3 Update Render**
- Render Dashboard → your service → Environment
- Add `STRIPE_WEBHOOK_SECRET` with the webhook secret
- Service will auto-redeploy

**6.4 Verify**
- Visit `/health` endpoint again
- `stripe_webhook_configured` should now be `true`

### Step 7: Enable GitHub Pages

**7.1 Update products.json**
```bash
# Copy products.json to docs folder
cp data/products.json docs/data/products.json
git add docs/data/products.json
git commit -m "Add products.json to storefront"
git push
```

**7.2 Enable GitHub Pages**
- GitHub repo → Settings → Pages
- Source: "Deploy from a branch"
- Branch: `main` (or `master`)
- Folder: `/docs`
- Save

**7.3 Wait for Deployment**
- Takes 1-2 minutes
- Your site will be at: `https://YOUR_USERNAME.github.io/budget-buddy-templates/`

**7.4 Test Storefront**
- Visit your GitHub Pages URL
- Products should load and display
- Click product cards to see detail pages

### Step 8: Create Your Templates

Now you need to actually create the Google Sheets templates!

**For each product:**

1. **Create the spreadsheet** following the spec in `/specs/`
2. **Test all formulas** and features
3. **Add instructions tab** with clear guidance
4. **Set sharing:** "Anyone with the link can view"
5. **Copy share URL** and file ID
6. **Update** `data/products.json`:
   ```json
   "files": [
     {
       "name": "Monthly Budget Spreadsheet.xlsx",
       "type": "google_sheets",
       "share_url": "https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit?usp=sharing",
       "file_id": "YOUR_SHEET_ID"
     }
   ]
   ```
7. **Take screenshots** for preview images
8. **Update** `preview_images` URLs in products.json
9. **Copy updated products.json** to docs/data/
10. **Commit and push** to GitHub

## 🧪 Testing

### Test the Complete Flow

**1. Test Purchase (Test Mode)**
```
1. Visit your GitHub Pages storefront
2. Click on a product
3. Click "Buy Now"
4. Use test card: 4242 4242 4242 4242
5. Any future date, any CVC, any ZIP
6. Complete purchase
```

**2. Verify Webhook**
- Check Render logs
- Should see "NEW PURCHASE DETECTED!"
- Should see "Delivery email sent successfully!"
- Should see "Sale logged to Google Sheets!"

**3. Check Email**
- Check inbox (and spam folder)
- Should receive delivery email
- Email should have download link
- Link should work

**4. Check Google Sheets**
- Open Sales Log sheet
- Should have new row with purchase details
- All fields should be populated

**5. Test Error Handling**
- Temporarily remove SendGrid API key from Render
- Make another test purchase
- Email will fail, but should be logged to Error Log
- Check Error Log sheet for error entry

### Common Test Issues

**Webhook not firing:**
- Check Stripe webhook delivery logs
- Verify endpoint URL is correct
- Check Render service is running

**Email not received:**
- Check spam folder
- Verify FROM_EMAIL is verified in SendGrid
- Check Render logs for errors
- Check SendGrid activity log

**Not logging to Sheets:**
- Verify service account has Editor access
- Check Sheet IDs are correct
- Verify JSON credentials are valid
- Check Render logs for errors

## 🎉 Going Live

Once everything works in test mode:

### 1. Switch Stripe to Live Mode

**1.1 Get Live Keys**
- Stripe Dashboard → Toggle test mode OFF
- Developers → API Keys
- Copy LIVE secret key (starts with `sk_live_`)

**1.2 Update Backend**
- Render → Environment
- Update `STRIPE_SECRET_KEY` to live key

**1.3 Re-sync Products**
```bash
export STRIPE_SECRET_KEY='sk_live_YOUR_KEY'
cd scripts
python sync_to_stripe.py --dry-run  # Preview
python sync_to_stripe.py            # Actually create
```

**1.4 Update Storefront**
```bash
cp data/products.json docs/data/products.json
git add docs/data/products.json
git commit -m "Update with live Stripe payment links"
git push
```

### 2. Configure Live Webhook

**2.1 Create Live Webhook**
- Stripe Dashboard (live mode) → Webhooks
- Add endpoint: `https://your-service.onrender.com/webhook`
- Select `checkout.session.completed`

**2.2 Update Secret**
- Get new webhook secret
- Update `STRIPE_WEBHOOK_SECRET` in Render

### 3. Final Tests

**3.1 Small Test Purchase**
- Buy your cheapest product with REAL card
- Verify entire flow works
- Refund in Stripe dashboard if needed

**3.2 Verify Everything**
- ✅ Email received?
- ✅ Links work?
- ✅ Logged to Sheets?
- ✅ Webhook shows success?

### 4. Launch! 🚀

You're live! Now focus on:
- Marketing (Pinterest, social media)
- Creating more products
- Gathering customer feedback
- Monitoring sales and errors

## 🔧 Troubleshooting

### Backend Issues

**Service won't start:**
- Check Render logs for Python errors
- Verify all environment variables are set
- Check requirements.txt installed successfully

**Health check returns 503:**
- Some environment variables are missing
- Check `/health` response to see which ones

**Webhook signature verification fails:**
- Check `STRIPE_WEBHOOK_SECRET` matches Stripe
- Verify webhook is configured for correct environment (test/live)

### Email Issues

**No email received:**
- Check spam folder
- Verify SendGrid API key
- Check FROM_EMAIL is verified
- Check Render logs for retry attempts
- Check SendGrid activity log

**Email has wrong links:**
- Verify `files[].share_url` in products.json
- Make sure share URL has proper permissions

### Sheets Issues

**Not logging sales:**
- Verify service account has Editor access
- Check Sheet IDs are correct
- Test manually: `python sheets_logger.py`
- Check Render logs for specific errors

**Permission denied errors:**
- Service account email needs Editor access on BOTH sheets
- Reshare sheets with service account

### Storefront Issues

**Products not loading:**
- Check `/data/products.json` exists in docs folder
- Open browser console for JavaScript errors
- Verify JSON is valid: `python -m json.tool data/products.json`

**Buy buttons don't work:**
- Check `stripe_payment_link` is populated
- Run sync script if links are missing
- Verify products.json copied to docs/data/

## ❓ FAQ

### General

**Q: How much does this cost to run?**  
A: Free! (up to limits)
- Render: Free tier (will sleep after inactivity)
- GitHub Pages: Free
- Stripe: 2.9% + $0.30 per transaction (no monthly fee)
- SendGrid: Free up to 100 emails/day
- Google Sheets: Free

**Q: What happens when I hit the free limits?**  
A:
- SendGrid: Upgrade to Essentials ($19.95/mo for 50k emails)
- Render: Upgrade to Starter ($7/mo for always-on)
- By then you'll be making enough to cover costs! 💰

**Q: Can I add more products?**  
A: Yes! See `data/README.md` for instructions.

**Q: Can I customize the design?**  
A: Yes! Edit `docs/assets/css/styles.css`. It's well-commented.

### Technical

**Q: Why does Render "sleep"?**  
A: Free tier services sleep after 15min of inactivity. First webhook wakes it (might take 30 seconds). Upgrade to Starter ($7/mo) for always-on.

**Q: Can I use my own domain?**  
A: Yes! Configure custom domain in GitHub Pages settings.

**Q: How do I backup my sales data?**  
A: Your Google Sheets Sales Log IS your backup! Download it anytime as CSV/Excel.

**Q: Can I refund a customer?**  
A: Yes, in Stripe Dashboard. Email is already sent though, so honor system!

### Business

**Q: Can I resell these exact templates?**  
A: This system is for you to sell YOUR templates. Create your own content!

**Q: What about taxes?**  
A: Stripe handles sales tax collection if you enable it. Consult a tax professional for income taxes.

**Q: How do I market this?**  
A: 
- Pinterest (huge for templates!)
- Social media
- SEO (blog posts about budgeting)
- Facebook groups
- Reddit (carefully, follow rules)

## 📝 Maintenance

### Regular Tasks

**Daily:**
- Check Error Log sheet for any issues
- Respond to support emails

**Weekly:**
- Review Sales Log
- Check Render logs for patterns
- Monitor SendGrid delivery rate

**Monthly:**
- Review and improve products based on feedback
- Create new products
- Update marketing

### Updating Products

When you update a template:

1. Update the Google Sheet
2. Increment version in products.json
3. Consider emailing existing customers
4. Update storefront copy if needed

### Adding Products

See `data/README.md` for detailed instructions on adding new products.

## 🎓 Learning More

### Detailed Documentation

- **Backend:** See `backend/README.md`
- **Products:** See `data/README.md`
- **Scripts:** See `scripts/README.md`

### External Resources

- [Stripe Docs](https://stripe.com/docs)
- [SendGrid Docs](https://docs.sendgrid.com/)
- [Google Sheets API](https://developers.google.com/sheets/api)
- [Render Docs](https://render.com/docs)

## 🤝 Support

If you get stuck:

1. Check this README carefully
2. Check relevant sub-READMEs (backend, scripts, data)
3. Check Render logs
4. Check Stripe webhook delivery logs
5. Check Google Sheets permissions
6. Search the error message

## 📄 License

This is YOUR business! Use, modify, and profit from it however you want.

The code is provided as-is for you to operate your digital product business.

---

**Built with ❤️ for non-developers who want to build something real.**

**You've got this! 💪 Now go make that $300/month!**
