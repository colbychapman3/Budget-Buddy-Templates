# Net Worth Dashboard - Product Specification

## Overview
Track total net worth (assets minus liabilities) over time. Perfect for measuring overall financial progress with visual charts and trend analysis.

## Tab Structure

### Tab 1: Dashboard
**Purpose:** Visual summary of current net worth and trends

**Layout:**
```
A1: "Net Worth Dashboard - [Date]"

A3: "Current Net Worth:"
B3: =SUM(Assets!C:C) - SUM(Liabilities!C:C)  [Large, bold font]

A4: "Total Assets:"
B4: =SUM(Assets!C:C)

A5: "Total Liabilities:"
B5: =SUM(Liabilities!C:C)

A7: "Change from Last Month:"
B7: [Calculate from History tab]

A8: "Change %:"
B8: [Percentage change]

A9: "Change from Last Year:"
B9: [Calculate from History tab]

A11: "Net Worth Trend:"
B11: =IF(B7>0,"📈 Increasing",IF(B7<0,"📉 Decreasing","➡️ Flat"))
```

**Asset Breakdown (Pie Chart Data):**
```
A13: "ASSETS BREAKDOWN"
A14: "Category"          B14: "Amount"      C14: "% of Total"
A15: "Cash & Checking"   B15: [SUM]         C15: [%]
A16: "Savings"           B16: [SUM]         C16: [%]
A17: "Investments"       B17: [SUM]         C17: [%]
A18: "Retirement"        B18: [SUM]         C18: [%]
A19: "Real Estate"       B19: [SUM]         C19: [%]
A20: "Vehicles"          B20: [SUM]         C20: [%]
A21: "Other"             B21: [SUM]         C21: [%]
```

**Liability Breakdown:**
```
A23: "LIABILITIES BREAKDOWN"
A24: "Category"             B24: "Amount"      C24: "% of Total"
A25: "Credit Cards"         B25: [SUM]         C25: [%]
A26: "Student Loans"        B26: [SUM]         C26: [%]
A27: "Auto Loans"           B27: [SUM]         C27: [%]
A28: "Mortgage"             B28: [SUM]         C28: [%]
A29: "Personal Loans"       B29: [SUM]         C29: [%]
A30: "Other"                B30: [SUM]         C30: [%]
```

**Charts:**
- Net Worth Trend Line Chart (from History tab)
- Asset Breakdown Pie Chart
- Liability Breakdown Pie Chart

---

### Tab 2: Assets
**Purpose:** List all assets with current values

**Columns:**
| Column | Header | Type | Description |
|--------|--------|------|-------------|
| A | Asset Name | Text | What the asset is |
| B | Category | Dropdown | Type of asset |
| C | Current Value | Currency | Current worth |
| D | Last Updated | Date | When value was last updated |
| E | Notes | Text | Optional details |

**Categories (Data Validation):**
- "Cash & Checking"
- "Savings"
- "Investments" (stocks, bonds, brokerage)
- "Retirement" (401k, IRA, pension)
- "Real Estate" (home value, rental properties)
- "Vehicles"
- "Other" (jewelry, collectibles, etc.)

**Pre-filled Examples:**
```
Row 2: "Main Checking", "Cash & Checking", $2,500, [Today's date], ""
Row 3: "Savings Account", "Savings", $10,000, [Today's date], ""
Row 4: "401(k)", "Retirement", $45,000, [Date], ""
Row 5: "Brokerage Account", "Investments", $8,500, [Date], ""
Row 6: "Home Value", "Real Estate", $275,000, [Date], "Zillow estimate"
Row 7: "Car", "Vehicles", $15,000, [Date], "KBB value"
Row 8: "Emergency Fund", "Savings", $6,000, [Date], ""
```

**Summary Row:**
```
Row 30: "TOTAL ASSETS", "", =SUM(C:C), "", ""
```

**Conditional Formatting:**
- Column D: Highlight yellow if >90 days old (needs updating)

---

### Tab 3: Liabilities
**Purpose:** List all debts with current balances

**Columns:**
| Column | Header | Type | Description |
|--------|--------|------|-------------|
| A | Debt Name | Text | What the debt is |
| B | Category | Dropdown | Type of debt |
| C | Current Balance | Currency | Amount owed |
| D | Interest Rate (%) | Number | APR |
| E | Monthly Payment | Currency | Required payment |
| F | Last Updated | Date | When balance was updated |
| G | Notes | Text | Optional details |

**Categories (Data Validation):**
- "Credit Cards"
- "Student Loans"
- "Auto Loans"
- "Mortgage"
- "Personal Loans"
- "Medical Debt"
- "Other"

**Pre-filled Examples:**
```
Row 2: "Mortgage", "Mortgage", $180,000, 3.75%, $1,200, [Date], "30-year fixed"
Row 3: "Car Loan", "Auto Loans", $12,000, 4.5%, $350, [Date], ""
Row 4: "Credit Card 1", "Credit Cards", $3,500, 18.99%, $105, [Date], ""
Row 5: "Student Loan", "Student Loans", $8,500, 6.8%, $125, [Date], ""
```

**Summary Row:**
```
Row 30: "TOTAL LIABILITIES", "", =SUM(C:C), "", =SUM(E:E), "", ""
```

**Additional Metrics:**
```
Row 32: "Average Interest Rate:", "", =AVERAGE(D:D), [Format as %]
Row 33: "Total Monthly Debt Payments:", "", =SUM(E:E)
```

**Conditional Formatting:**
- Column D (Interest Rate): Red if >10%, Yellow if 5-10%, Green if <5%
- Column F: Highlight yellow if >30 days old

---

### Tab 4: History
**Purpose:** Track net worth over time (monthly snapshots)

**Columns:**
| Column | Header | Type | Description |
|--------|--------|------|-------------|
| A | Date | Date | Snapshot date |
| B | Total Assets | Currency | Assets on this date |
| C | Total Liabilities | Currency | Liabilities on this date |
| D | Net Worth | Formula | B - C |
| E | Change from Previous | Formula | Difference from last month |
| F | % Change | Formula | Percentage change |

**Formulas:**
```
D2: =B2-C2
E2: =D2-D1  (Blank for first entry)
F2: =IF(D1<>0,(E2/D1),0)  [Format as %]
```

**Instructions at top:**
```
A1: "📊 MONTHLY NET WORTH HISTORY"
A2: "Add a new row each month with your current totals. This creates your trend!"
```

**Sample Entries:**
```
Row 4: 1/1/2024, $362,000, $203,500, $158,500, "", ""
Row 5: 2/1/2024, $365,000, $201,800, $163,200, $4,700, 2.97%
Row 6: 3/1/2024, $368,500, $200,100, $168,400, $5,200, 3.19%
```

**Quick Add Button Concept:**
```
A2: "👆 To add this month's snapshot, copy totals from Dashboard and paste as new row"
```

---

### Tab 5: Goals
**Purpose:** Set and track net worth goals

**Layout:**
```
A1: "Net Worth Goals 🎯"

A3: "Current Net Worth:"           B3: =Dashboard!B3

A5: "SHORT-TERM GOAL (1 Year)"
A6: "Target Net Worth:"            B6: [User Input]
A7: "Target Date:"                 B7: [User Input Date]
A8: "Amount to Grow:"              B8: =B6-B3
A9: "Monthly Increase Needed:"     B9: =B8/Months_Until_Target
A10: "On Track?"                   B10: [Calculate based on trend]

A12: "MEDIUM-TERM GOAL (5 Years)"
A13: "Target Net Worth:"           B13: [User Input]
A14: "Target Date:"                B14: [User Input Date]
A15: "Amount to Grow:"             B15: =B13-B3
A16: "Monthly Increase Needed:"    B16: =B15/Months_Until_Target
A17: "Annual Increase Needed:"     B17: =B15/5

A19: "LONG-TERM GOAL (10+ Years)"
A20: "Target Net Worth:"           B20: [User Input]
A21: "Target Date:"                B21: [User Input Date]
A22: "Amount to Grow:"             B22: =B20-B3
A23: "Annual Increase Needed:"     B23: =B22/Years_Until_Target
```

**Milestone Goals:**
```
A25: "MILESTONE TRACKER"
A26: "Milestone"                      B26: "Target"        C26: "Status"
A27: "Positive Net Worth"             B27: $0              C27: [Formula]
A28: "$50,000 Net Worth"              B28: $50,000         C28: [Formula]
A29: "$100,000 Net Worth"             B29: $100,000        C29: [Formula]
A30: "$250,000 Net Worth"             B30: $250,000        C30: [Formula]
A31: "$500,000 Net Worth"             B31: $500,000        C31: [Formula]
A32: "$1,000,000 Net Worth (Millionaire!)"  B32: $1,000,000  C32: [Formula]
```

**Formulas:**
```
C27: =IF(Dashboard!$B$3>=B27,"✅ ACHIEVED!",TEXT(Dashboard!$B$3/B27,"0%")&" there")
```

**Conditional Formatting:**
- Achieved milestones: Green background

---

### Tab 6: Insights
**Purpose:** Financial ratios and insights

**Metrics:**
```
A1: "Financial Health Insights 📊"

A3: "LIQUIDITY METRICS"
A4: "Cash & Liquid Savings:"         B4: [Sum of cash + savings]
A5: "Emergency Fund Coverage:"       B5: [Months of expenses covered]
A6: "Liquid Assets % of Net Worth:" B6: [%]

A8: "DEBT METRICS"
A9: "Debt-to-Asset Ratio:"          B9: =Liabilities!C30/Assets!C30  [Format as %]
A10: "Debt-to-Income Ratio:"        B10: [Requires income input]
A11: "Credit Card Debt:"            B11: [Sum credit cards]
A12: "Student Loan Debt:"           B12: [Sum student loans]

A14: "INVESTMENT METRICS"
A15: "Total Invested:"              B15: [Sum investments + retirement]
A16: "Investment % of Net Worth:"   B16: [%]
A17: "Real Estate % of Net Worth:"  B17: [%]

A19: "NET WORTH COMPOSITION"
A20: "Liquid Assets:"               B20: [Amount]    C20: [%]
A21: "Invested Assets:"             B21: [Amount]    C21: [%]
A22: "Real Estate:"                 B22: [Amount]    C22: [%]
A23: "Other Assets:"                B23: [Amount]    C23: [%]

A25: "HEALTH INDICATORS"
A26: "Debt-to-Asset Ratio:"
B26: =IF(B9<0.2,"✅ Excellent (<20%)",IF(B9<0.4,"🟢 Good (20-40%)",IF(B9<0.6,"🟡 Fair (40-60%)","🔴 High (>60%)")))

A27: "Liquidity:"
B27: =IF(B5>=6,"✅ Excellent (6+ months)",IF(B5>=3,"🟢 Good (3-6 months)",IF(B5>=1,"🟡 Fair (1-3 months)","🔴 Low (<1 month)")))

A28: "Investment Allocation:"
B28: =IF(B16>=0.15,"✅ Well invested (>15%)",IF(B16>=0.05,"🟡 Some investments (5-15%)","🔴 Under-invested (<5%)"))
```

---

### Tab 7: Instructions
**Purpose:** User guide

**Content:**

```markdown
# How to Use Your Net Worth Dashboard

Your net worth is your financial "score" - it's everything you OWN minus everything you OWE. Tracking it helps you see if you're moving in the right direction!

## What is Net Worth?

**Net Worth = Assets - Liabilities**

- **Assets**: What you OWN (cash, investments, house, car)
- **Liabilities**: What you OWE (credit cards, loans, mortgage)

**Example:**
- Assets: $100,000
- Liabilities: $40,000
- Net Worth: $60,000

## Getting Started

### Step 1: Make Your Copy
1. File → Make a Copy
2. Save to Google Drive
3. Rename to "My Net Worth Tracker"

### Step 2: List Your Assets
1. Go to "Assets" tab
2. List everything you own with monetary value:
   - Bank accounts (checking, savings)
   - Investments (brokerage, stocks)
   - Retirement accounts (401k, IRA)
   - Real estate (home value from Zillow/Redfin)
   - Vehicles (KBB value)
   - Other valuables
3. Enter current values
4. Update the "Last Updated" date

### Step 3: List Your Liabilities
1. Go to "Liabilities" tab
2. List everything you owe:
   - Mortgage
   - Car loans
   - Student loans
   - Credit card balances
   - Personal loans
3. Enter current balances
4. Include interest rates and monthly payments

### Step 4: Check Your Dashboard
1. Go to "Dashboard" tab
2. Your net worth calculates automatically!
3. See breakdown of assets and liabilities

### Step 5: Track Over Time
1. Once a month, update your asset and liability values
2. Go to "History" tab
3. Add a new row with the date and current totals
4. Watch your net worth trend grow!

### Step 6: Set Goals
1. Go to "Goals" tab
2. Set short-term and long-term net worth goals
3. See what monthly increase you need
4. Track progress toward milestones

## How to Update (Monthly Routine)

**1st of every month:**

1. Update "Assets" tab:
   - Check bank balances
   - Check investment/retirement account values
   - Update home value (quarterly is fine)
   - Update vehicle value (annually is fine)

2. Update "Liabilities" tab:
   - Check credit card balances
   - Check loan balances
   - Update from latest statements

3. Add to "History" tab:
   - Add new row
   - Copy totals from Dashboard
   - See your progress!

**Time needed: 15-20 minutes per month**

## What's a "Good" Net Worth?

It varies by age, but here are rough targets:

**Age 25:** $10,000 - $50,000
**Age 30:** $50,000 - $150,000
**Age 35:** $100,000 - $300,000
**Age 40:** $200,000 - $500,000
**Age 50:** $400,000 - $1,000,000
**Age 60:** $800,000 - $2,000,000+

**More important than the number: Is it GROWING?**

## How to Increase Your Net Worth

### Increase Assets:
✅ Save more money
✅ Invest regularly
✅ Increase retirement contributions
✅ Increase income
✅ Let investments grow

### Decrease Liabilities:
✅ Pay off high-interest debt
✅ Make extra mortgage payments
✅ Avoid taking on new debt
✅ Refinance high-interest loans

## Common Questions

**Q: Should I include my car?**
A: Yes, use current market value (Kelly Blue Book)

**Q: Should I include my home?**
A: Yes, use estimated market value (Zillow, Redfin), not what you paid

**Q: What if my net worth is negative?**
A: That's okay! Many young people start negative (student loans). Track it to watch it improve.

**Q: Should I include 401(k) even though I can't access it?**
A: Yes! It's your money, it counts.

**Q: How often should I update?**
A: Monthly is ideal. Quarterly is acceptable. Less than that and you lose the trend.

**Q: My house value fluctuates. What should I use?**
A: Use Zillow estimate or similar. Update quarterly. It doesn't need to be exact.

**Q: Should I include items like furniture, electronics?**
A: Only if valuable (>$1,000) and sellable. Most people skip small items.

## Insights Tab Explained

**Debt-to-Asset Ratio:**
- <20%: Excellent
- 20-40%: Good
- 40-60%: Fair
- >60%: Too much debt

**Emergency Fund Coverage:**
- 6+ months: Excellent
- 3-6 months: Good
- 1-3 months: Fair
- <1 month: Needs attention

**Investment %:**
- >15% of net worth: Well invested
- 5-15%: Some investments
- <5%: Under-invested

## Tips for Success

✅ **Update regularly**: Set calendar reminder for 1st of month
✅ **Be honest**: Use real numbers, not aspirational ones
✅ **Don't obsess**: Monthly check-ins are enough
✅ **Focus on trend**: Month-to-month varies, look at 6-12 month trend
✅ **Celebrate growth**: Even $100/month increase = $1,200/year!

## Need Help?

Email: support@budgetbuddytemplates.com

---

**Tracking your net worth is the best way to see your overall financial progress. You've got this! 💪**
```

---

## Technical Specifications

### Key Formulas
- SUM for totals
- SUMIF for category totals
- Percentage calculations
- Conditional status messages
- Trend calculations (change over time)

### Data Validation
- Category dropdowns for assets
- Category dropdowns for liabilities

### Charts
1. Net Worth Trend Line Chart (from History tab)
2. Asset Breakdown Pie Chart
3. Liability Breakdown Pie Chart

### Conditional Formatting
1. Positive/negative net worth color
2. Old data highlighting (needs update)
3. Interest rate colors (high/medium/low)
4. Progress to goals
5. Achieved milestones

### Cell Protection
- Protect formula cells
- Allow editing: Asset/liability values, dates, notes

---

## File Delivery
- Format: Google Sheets
- Size: <1 MB
- Permissions: Anyone with link can copy
