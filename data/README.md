# Products Data - README

This folder contains the **single source of truth** for all Budget Buddy Templates products.

## Files

- **`products.json`** - Master list of all products with complete metadata

## Products.json Structure

Each product in the JSON array has the following fields:

### Required Fields

| Field | Type | Description | Example |
|-------|------|-------------|--------|
| `id` | string | Unique identifier for the product | `"monthly-budget-v1"` |
| `name` | string | Display name of the product | `"Monthly Budget Spreadsheet"` |
| `slug` | string | URL-safe version for product pages | `"monthly-budget-spreadsheet"` |
| `category` | string | Product category | `"budgeting"`, `"debt"`, `"savings"` |
| `description` | string | Short marketing description (1-2 sentences) | Used on product cards |
| `long_description` | string | Longer description (2-3 sentences) | Used on product detail pages |
| `features` | array | List of key features (5-7 bullet points) | Each item is a string |
| `price_usd` | number | Price in US dollars | `9.99` |
| `files` | array | List of file objects (see below) | Google Sheets links |
| `preview_images` | array | URLs to preview/screenshot images | Used on storefront |
| `status` | string | Product availability | `"active"` or `"inactive"` |
| `version` | string | Product version | `"1.0"` |

### Stripe Fields (Managed by sync script)

| Field | Type | Description |
|-------|------|-------------|
| `stripe_product_id` | string | Stripe Product ID (e.g., `"prod_ABC123"`) |
| `stripe_price_id` | string | Stripe Price ID (e.g., `"price_XYZ789"`) |
| `stripe_payment_link` | string | Stripe Payment Link URL |

**Note:** These fields are automatically populated by the `sync_to_stripe.py` script. Don't edit them manually unless you know what you're doing.

### File Object Structure

```json
{
  "name": "Monthly Budget Spreadsheet.xlsx",
  "type": "google_sheets",
  "share_url": "https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit?usp=sharing",
  "file_id": "YOUR_SHEET_ID"
}
```

## How to Add a New Product

### Step 1: Create the Product Specification

1. Create a new markdown file in `/specs/` folder
2. Follow the format of existing spec files (see `monthly-budget-spreadsheet.md` as example)
3. Document all tabs, formulas, and features

### Step 2: Create the Actual Spreadsheet

1. Build the Google Sheets template based on your spec
2. Test all formulas and features
3. Add an "Instructions" tab with clear user guidance
4. Set sharing to: **"Anyone with the link can view"**
5. Copy the share URL and file ID

### Step 3: Take Preview Screenshots

1. Take 2-3 screenshots of the spreadsheet showing key features
2. Save as PNG or JPG (1200px wide recommended)
3. Upload to Google Drive or image hosting
4. Copy the public URLs

### Step 4: Add to products.json

1. Open `products.json`
2. Add a new product object to the array
3. Fill in all required fields:

```json
{
  "id": "your-product-v1",
  "name": "Your Product Name",
  "slug": "your-product-name",
  "category": "budgeting",
  "description": "Short description for cards (1-2 sentences)",
  "long_description": "Longer description for product page (2-3 sentences)",
  "features": [
    "First key feature",
    "Second key feature",
    "Third key feature",
    "Fourth key feature",
    "Fifth key feature"
  ],
  "price_usd": 9.99,
  "files": [
    {
      "name": "Your Product.xlsx",
      "type": "google_sheets",
      "share_url": "https://docs.google.com/spreadsheets/d/YOUR_ID/edit?usp=sharing",
      "file_id": "YOUR_SHEET_ID"
    }
  ],
  "preview_images": [
    "https://your-image-host.com/screenshot1.png",
    "https://your-image-host.com/screenshot2.png"
  ],
  "status": "active",
  "version": "1.0",
  "stripe_product_id": "",
  "stripe_price_id": "",
  "stripe_payment_link": ""
}
```

4. Leave the Stripe fields empty - the sync script will fill them
5. Make sure the JSON is valid (no trailing commas, proper quotes)

### Step 5: Create Product Page

1. Copy an existing product HTML page from `/docs/products/`
2. Rename it to match your slug (e.g., `your-product-name.html`)
3. Update the content to match your new product
4. Or use the template to dynamically load from JSON

### Step 6: Sync to Stripe

1. Run the Stripe sync script:
   ```bash
   cd scripts
   python sync_to_stripe.py --dry-run  # Preview changes first
   python sync_to_stripe.py            # Actually create in Stripe
   ```
2. The script will:
   - Create the product in Stripe
   - Create the price
   - Generate a Payment Link
   - Update `products.json` with Stripe IDs

### Step 7: Deploy

1. Copy updated `products.json` to `/docs/data/products.json`
2. Commit and push to GitHub
3. GitHub Pages will automatically update
4. Test the purchase flow end-to-end

## How to Update a Product

### Update Price

1. Change `price_usd` in `products.json`
2. Run `sync_to_stripe.py`
3. This will create a NEW price in Stripe (Stripe doesn't allow price edits)
4. The old payment link will still work with the old price
5. Update your marketing materials with the new payment link

### Update Description/Features

1. Edit the fields in `products.json`
2. Run `sync_to_stripe.py` to update Stripe product metadata
3. Copy to `/docs/data/products.json`
4. Push to GitHub

### Update Files (New Version)

1. Update the spreadsheet
2. Increment version number (e.g., `"1.0"` → `"1.1"`)
3. Update `files` array with new share URL
4. All future purchases will get the new version
5. Consider emailing existing customers about the update

### Deactivate a Product

1. Change `status` to `"inactive"` in `products.json`
2. The storefront will automatically hide it
3. Existing Stripe payment links will still work (for those who have them)
4. To fully disable, archive the product in Stripe dashboard

## Validation

### Check JSON Syntax

```bash
# Use Python to validate JSON
python -m json.tool products.json

# Or use jq (if installed)
jq . products.json
```

If there's a syntax error, these commands will show you where.

### Required Fields Checklist

Before adding a new product, verify:

- [ ] `id` is unique and follows naming convention (`product-name-v1`)
- [ ] `slug` matches the HTML filename (without .html)
- [ ] `description` is 1-2 sentences (for cards)
- [ ] `long_description` is 2-3 sentences (for detail page)
- [ ] `features` array has 5-7 items
- [ ] `price_usd` is a number, not a string
- [ ] `files[0].share_url` is a valid Google Sheets link
- [ ] `files[0].file_id` matches the ID in the URL
- [ ] `preview_images` has at least one image URL
- [ ] `status` is `"active"` or `"inactive"`
- [ ] `version` follows semantic versioning

## Product Categories

Use these standardized categories:

- `budgeting` - Monthly budgets, expense tracking
- `debt` - Debt payoff, loan calculators
- `savings` - Emergency funds, savings goals
- `planning` - Annual expenses, financial planning
- `wealth-tracking` - Net worth, asset tracking
- `business` - Business budgets, P&L (future)
- `investment` - Investment tracking (future)

## Troubleshooting

### Product not showing on storefront

- Check `status` is `"active"`
- Verify `products.json` is valid JSON
- Make sure `/docs/data/products.json` is updated
- Clear browser cache
- Check browser console for JS errors

### Stripe sync fails

- Verify `STRIPE_SECRET_KEY` is set
- Check you're using the correct API key (test vs live)
- Verify JSON is valid
- Check script output for specific error messages

### Purchase flow not working

- Verify `stripe_payment_link` is not empty
- Test the payment link directly in browser
- Check Stripe webhook is configured
- Check backend logs for errors

### Files not accessible

- Verify Google Sheets sharing is set to "Anyone with link"
- Test the URL in incognito mode
- Make sure the file hasn't been deleted or moved

## Best Practices

1. **Always test**: Test purchase flow end-to-end after any product changes
2. **Backup**: Keep backup copies of `products.json` before major edits
3. **Version control**: Commit `products.json` changes with clear messages
4. **Pricing**: Keep prices in $X.99 format for psychological pricing
5. **Descriptions**: Use benefit-focused language ("Track your spending" vs "Has expense tracking")
6. **Features**: Lead with the most important/unique features
7. **Images**: Use high-quality screenshots that show the product in action
8. **Testing**: Always run `--dry-run` before syncing to Stripe

## Need Help?

If you're stuck:

1. Check the root `README.md` for architecture overview
2. Check `backend/README.md` for backend-specific issues
3. Re-read this file carefully
4. Check Stripe dashboard for product/price status
5. Check browser console and backend logs for errors

---

**Remember: `products.json` is the single source of truth. Everything else (storefront, backend, Stripe) reads from this file.**
