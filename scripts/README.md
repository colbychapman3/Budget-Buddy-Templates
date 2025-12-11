# Scripts

Utility scripts for managing Budget Buddy Templates.

## sync_to_stripe.py

Syncs products from `../data/products.json` to Stripe.

### What It Does

1. Reads all active products from `products.json`
2. For each product:
   - Creates or updates the Stripe Product
   - Creates a Price (with the specified amount)
   - Creates a Payment Link (for easy selling)
3. Updates `products.json` with Stripe IDs and payment link URLs

### Prerequisites

1. **Stripe Account:**
   - Sign up at [stripe.com](https://stripe.com)
   - Get your API keys: Dashboard → Developers → API Keys

2. **Install Dependencies:**
   ```bash
   pip install stripe python-dotenv
   ```

3. **Set API Key:**
   ```bash
   # Mac/Linux
   export STRIPE_SECRET_KEY='sk_test_...'
   
   # Windows CMD
   set STRIPE_SECRET_KEY=sk_test_...
   
   # Windows PowerShell
   $env:STRIPE_SECRET_KEY='sk_test_...'
   ```

### Usage

#### Dry Run (Preview Only)

Always run with `--dry-run` first to see what will happen:

```bash
cd scripts
python sync_to_stripe.py --dry-run
```

This will:
- Show you what products will be created/updated
- Show you what prices will be created
- Show you what payment links will be created
- **NOT** actually make any changes to Stripe
- **NOT** update products.json

#### Actual Sync

Once you're happy with the dry run preview:

```bash
python sync_to_stripe.py
```

This will:
- Actually create/update products in Stripe
- Actually create prices
- Actually create payment links
- Update products.json with Stripe IDs

### Test Mode vs Live Mode

**IMPORTANT:** Always start with test mode!

**Test Mode Keys:**
- Secret key starts with `sk_test_`
- Use test credit cards (4242 4242 4242 4242)
- No real money involved
- Perfect for testing

**Live Mode Keys:**
- Secret key starts with `sk_live_`
- Real credit cards
- Real money!
- Only use when everything is tested and ready

### What Gets Updated in products.json

The script updates three fields for each product:

```json
{
  "stripe_product_id": "prod_ABC123",
  "stripe_price_id": "price_XYZ789",
  "stripe_payment_link": "https://buy.stripe.com/test_dR6..."
}
```

These are used by:
- **Backend:** To match webhook events to products (via price_id)
- **Storefront:** To show "Buy Now" buttons (via payment_link)

### Running Multiple Times

It's **safe to run this script multiple times**:

- If product already exists: Updates it
- If price matches: Reuses existing price
- If price changed: Creates new price (Stripe doesn't allow editing prices)
- If payment link exists and price unchanged: Reuses it
- If payment link doesn't exist or price changed: Creates new one

### Updating Prices

If you change a product's `price_usd` in products.json:

1. Run the sync script
2. It will create a NEW price (Stripe doesn't allow editing prices)
3. It will create a NEW payment link pointing to the new price
4. Your storefront will automatically use the new payment link
5. **Note:** The old payment link still works with the old price (for anyone who saved it)

### Updating Product Details

If you change product name, description, or features:

1. Update `products.json`
2. Run the sync script (updates Stripe product metadata)
3. Copy updated `products.json` to `docs/data/products.json`
4. Commit and push (GitHub Pages will update)

### Troubleshooting

#### "STRIPE_SECRET_KEY not set"

**Solution:** Set the environment variable (see Prerequisites above)

#### "products.json not found"

**Solution:** Run from the `scripts/` folder, or fix the path

#### "Invalid API Key"

**Causes:**
- Key is incorrect (typo?)
- Key is for wrong account
- Key has been deleted in Stripe dashboard

**Solution:** Get a fresh key from Stripe Dashboard → Developers → API Keys

#### "Product not created"

**Check:**
- Stripe API key has correct permissions
- You're not hitting rate limits (unlikely with 5 products)
- Check the error message for specifics

#### Script crashes

**Check:**
- `stripe` library is installed (`pip install stripe`)
- `products.json` is valid JSON
- You have internet connection

### Example Output

**Dry Run:**
```
================================================================================
🔄 STRIPE PRODUCT SYNC
================================================================================

⚠️ DRY RUN MODE - No actual changes will be made

✓ Using Stripe TEST mode (safe for testing)
✓ Loaded 5 products from ../data/products.json

Found 5 active products to sync

[1/5] Processing Monthly Budget Spreadsheet...
================================================================================
Product: Monthly Budget Spreadsheet
ID: monthly-budget-v1
Price: $9.99
================================================================================

🆕 Creating new Stripe product...
  [DRY RUN] Would create product:
    Name: Monthly Budget Spreadsheet
    Description: Take control of your finances...
    Metadata: product_id=monthly-budget-v1

💰 Creating price...
  [DRY RUN] Would create price:
    Amount: $9.99 (999 cents)
    Currency: USD
    Product: prod_PLACEHOLDER

🔗 Creating payment link...
  [DRY RUN] Would create payment link:
    Price: price_PLACEHOLDER
    URL: https://buy.stripe.com/PLACEHOLDER

✅ Product sync complete!

... (4 more products)

================================================================================
💾 [DRY RUN] Would save updated products to products.json
================================================================================

================================================================================
🏁 SYNC COMPLETE
================================================================================

Products processed: 5
Successfully synced: 5

⚠️ This was a DRY RUN - no actual changes were made
Run without --dry-run to actually sync to Stripe
```

**Actual Run:**
```
================================================================================
🔄 STRIPE PRODUCT SYNC
================================================================================

✓ Using Stripe TEST mode (safe for testing)
✓ Loaded 5 products from ../data/products.json

Found 5 active products to sync

[1/5] Processing Monthly Budget Spreadsheet...
================================================================================
Product: Monthly Budget Spreadsheet
ID: monthly-budget-v1
Price: $9.99
================================================================================

🆕 Creating new Stripe product...
✓ Created product: prod_ABC123XYZ

💰 Creating price...
✓ Created price: price_DEF456UVW ($9.99)

🔗 Creating payment link...
✓ Created payment link: https://buy.stripe.com/test_dR6...

✅ Product sync complete!

... (4 more products)

================================================================================
💾 SAVING UPDATED PRODUCTS
================================================================================
✓ Saved updated products to ../data/products.json

================================================================================
🏁 SYNC COMPLETE
================================================================================

Products processed: 5
Successfully synced: 5

✅ All changes saved!

Next steps:
1. Check products.json for updated Stripe IDs
2. Copy products.json to docs/data/products.json (for storefront)
3. Test a purchase with a test card (4242 4242 4242 4242)
4. Check that webhook, email, and sheets logging all work
```

### After Running

1. **Check products.json:**
   - All `stripe_product_id` fields should be filled
   - All `stripe_price_id` fields should be filled
   - All `stripe_payment_link` fields should have URLs

2. **Copy to docs folder:**
   ```bash
   cp ../data/products.json ../docs/data/products.json
   ```

3. **Test a payment link:**
   - Copy one of the payment links
   - Open in browser
   - Test with card 4242 4242 4242 4242
   - Check that webhook fires
   - Check that email is sent
   - Check that sale is logged in Google Sheets

4. **Commit changes:**
   ```bash
   git add ../data/products.json ../docs/data/products.json
   git commit -m "Update products with Stripe IDs and payment links"
   git push
   ```

### Going Live

When you're ready to accept real payments:

1. **Switch Stripe to Live Mode:**
   - Stripe Dashboard → Toggle test mode off
   - Get your LIVE secret key (starts with `sk_live_`)

2. **Update environment variables:**
   - Backend (Render): Update `STRIPE_SECRET_KEY` to live key
   - Backend (Render): Update `STRIPE_WEBHOOK_SECRET` with live webhook secret
   - Local: `export STRIPE_SECRET_KEY='sk_live_...'`

3. **Run sync script with live key:**
   ```bash
   python sync_to_stripe.py --dry-run  # Preview first!
   python sync_to_stripe.py            # Actually create
   ```

4. **Update storefront:**
   ```bash
   cp ../data/products.json ../docs/data/products.json
   git commit -m "Update with live Stripe payment links"
   git push
   ```

5. **Set up live webhook in Stripe:**
   - Same process as test webhook
   - Use your production backend URL
   - Update `STRIPE_WEBHOOK_SECRET` in Render

6. **Test with real card (small amount!):**
   - Buy your cheapest product
   - Verify entire flow works
   - Refund the test purchase in Stripe dashboard

7. **Launch! 🚀**

### Security Notes

- **Never commit API keys to Git!**
- Use environment variables only
- Keep test and live keys separate
- Rotate keys if they're ever exposed
- Test mode first, live mode only when ready

---

**This script is designed to be safe and idempotent. When in doubt, run with --dry-run first! 🙏**
