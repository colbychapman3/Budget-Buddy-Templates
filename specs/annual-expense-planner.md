# Annual Expense Planner - Product Specification

## Overview
Plan for irregular and annual expenses (insurance, property taxes, holidays, etc.) so they don't catch you off guard. Calculate monthly savings needed and track progress.

## Tab Structure

### Tab 1: Dashboard
**Purpose:** Overview of annual expense planning

**Layout:**
```
A1: "Annual Expense Planner - [Year]"

A3: "Total Annual Expenses:"        B3: =SUM('Expense List'!E:E)
A4: "Amount Saved So Far:"          B4: =SUM('Savings Log'!C:C)
A5: "Amount Still Needed:"          B5: =B3-B4
A6: "Monthly Savings Required:"     B6: =B5/Months_Remaining_In_Year

A8: "Overall Progress:"
B8: =IF(B3>0,B4/B3,0)  [Format as %]

A10: "Status:"
B10: =IF(B8>=0.9,"✅ Almost There!",IF(B8>=0.5,"🟢 On Track",IF(B8>=0.25,"🟡 Catching Up","🔴 Needs Attention")))

A12: "Next 3 Upcoming Expenses:"
A13: [Pull from Expense List, sorted by date]
```

**Quick Stats:**
```
A15: "BREAKDOWN BY CATEGORY"
A16: "Category"           B16: "Total"          C16: "% of Budget"
A17: "Insurance"          B17: [SUM]            C17: [%]
A18: "Taxes & Fees"       B18: [SUM]            C18: [%]
A19: "Holidays & Gifts"   B19: [SUM]            C19: [%]
A20: "Home & Auto"        B20: [SUM]            C20: [%]
A21: "Subscriptions"      B21: [SUM]            C21: [%]
A22: "Other"              B22: [SUM]            C22: [%]
```

**Conditional Formatting:**
- Progress percentage: Red <30%, Yellow 30-70%, Green >70%

---

### Tab 2: Expense List
**Purpose:** Comprehensive list of all annual/irregular expenses

**Columns:**
| Column | Header | Type | Description |
|--------|--------|------|-------------|
| A | Expense Name | Text | What the expense is |
| B | Category | Dropdown | Type of expense |
| C | Due Month | Dropdown | When it's due (Jan-Dec) |
| D | Due Date | Date | Specific date if known |
| E | Amount | Currency | How much it costs |
| F | Saved So Far | Formula | Amount saved for this |
| G | Still Need | Formula | Remaining amount |
| H | Status | Formula | Fully funded or not |

**Categories (Data Validation):**
- "Insurance" (auto, home, life, health)
- "Taxes & Fees" (property tax, HOA, vehicle registration)
- "Holidays & Gifts" (Christmas, birthdays)
- "Home & Auto" (maintenance, repairs)
- "Subscriptions" (annual software, memberships)
- "Other"

**Pre-filled Examples:**
```
Row 2: "Car Insurance", "Insurance", "March", 3/15/2024, $650, [Formula], [Formula], [Formula]
Row 3: "Property Tax", "Taxes & Fees", "October", 10/1/2024, $2,200, [Formula], [Formula], [Formula]
Row 4: "Christmas Gifts", "Holidays & Gifts", "December", 12/15/2024, $800, [Formula], [Formula], [Formula]
Row 5: "HOA Fees", "Taxes & Fees", "January", 1/1/2024, $400, [Formula], [Formula], [Formula]
Row 6: "Amazon Prime", "Subscriptions", "May", 5/1/2024, $139, [Formula], [Formula], [Formula]
Row 7: "Vehicle Registration", "Taxes & Fees", "June", 6/30/2024, $125, [Formula], [Formula], [Formula]
```

**Formulas:**
```
F2: =SUMIFS('Savings Log'!C:C, 'Savings Log'!B:B, A2)
(Sum all savings for this specific expense)

G2: =MAX(0,E2-F2)

H2: =IF(F2>=E2,"✅ Funded",TEXT(F2/E2,"0%")&" saved")
```

**Summary Row:**
```
Row 25: "TOTAL", "", "", "", =SUM(E:E), =SUM(F:F), =SUM(G:G), ""
```

**Conditional Formatting:**
- Column H: Green for "✅ Funded"
- Column G: Red if amount due within 60 days and not fully funded

---

### Tab 3: Savings Log
**Purpose:** Track contributions toward annual expenses

**Columns:**
| Column | Header | Type | Description |
|--------|--------|------|-------------|
| A | Date | Date | When you saved |
| B | For Expense | Dropdown | Which expense this is for |
| C | Amount | Currency | How much you saved |
| D | Notes | Text | Optional notes |

**Dropdown for Column B:**
- Pull from Expense List names
- Or "General Annual Expense Fund"

**Example Entries:**
```
Row 2: 1/15/2024, "Car Insurance", $100, "Monthly contribution"
Row 3: 1/15/2024, "Property Tax", $200, "Monthly contribution"
Row 4: 1/15/2024, "Christmas Gifts", $67, "Monthly contribution"
Row 5: 2/1/2024, "General Annual Expense Fund", $500, "Tax refund"
```

**Summary:**
```
Row 30: "TOTAL SAVED", "", =SUM(C:C), ""
Row 31: "Number of Contributions", "", =COUNTA(C2:C29), ""
Row 32: "Average Contribution", "", =AVERAGE(C2:C29), ""
```

---

### Tab 4: Monthly Plan
**Purpose:** Break down annual expenses into monthly savings goals

**Layout:**
```
A1: "Monthly Savings Plan"
A2: "To be ready for all annual expenses, save this much each month:"

A4: "Total Annual Expenses:"     B4: ='Expense List'!E25
A5: "Divided by 12 months:"      B5: =B4/12
A6: "Recommended Monthly Save:"  B6: =B5  [Highlighted/Bold]
```

**Monthly Tracker:**
```
A8: "Month"      B8: "Goal"      C8: "Actual"    D8: "Difference"  E8: "Cumulative"
A9: "January"    B9: [Formula]   C9: =SUMIFS('Savings Log'!C:C, 'Savings Log'!A:A, ">="&DATE(2024,1,1), 'Savings Log'!A:A, "<"&DATE(2024,2,1))
D9: =C9-B9
E9: =C9

A10: "February"  B10: [Formula]  C10: [SUMIFS]  D10: =C10-B10  E10: =E9+C10
...
A20: "December"  B20: [Formula]  C20: [SUMIFS]  D20: =C20-B20  E20: =E19+C20
```

**Goal Calculation:**
```
B9: =Dashboard!$B$3/12
(Or if you want to prorate based on when expenses are due, more complex formula)
```

**Summary:**
```
A22: "TOTAL", =SUM(B9:B20), =SUM(C9:C20), =SUM(D9:D20), ""
A23: "Months On Track:", "", =COUNTIF(D9:D20,">=0"), "", ""
```

**Conditional Formatting:**
- Column D: Green if ≥0, Red if <0

---

### Tab 5: Payment Tracker
**Purpose:** Log when annual expenses are actually paid

**Columns:**
| Column | Header | Type | Description |
|--------|--------|------|-------------|
| A | Date Paid | Date | When you paid |
| B | Expense Name | Dropdown | What you paid |
| C | Amount Paid | Currency | How much |
| D | Payment Method | Dropdown | How you paid |
| E | Confirmation # | Text | Receipt/confirmation |

**Payment Method Options:**
- "Checking Account"
- "Savings Account"
- "Credit Card"
- "Cash"

**Example:**
```
Row 2: 3/15/2024, "Car Insurance", $650, "Checking Account", "INV-2024-0315"
Row 3: 10/1/2024, "Property Tax", $2,200, "Checking Account", "TAX-2024-1001"
```

**Summary:**
```
Row 25: "TOTAL PAID", "", =SUM(C:C), "", ""
Row 26: "Expenses Paid", "", =COUNTA(B2:B24), "", ""
Row 27: "Remaining Expenses", "", =COUNTA('Expense List'!A:A)-COUNTA(B2:B24), "", ""
```

---

### Tab 6: Calendar View
**Purpose:** Visual calendar showing when expenses are due

**Layout:**

Create a 12-month calendar showing:
- Month name
- Expenses due that month
- Total amount due that month
- Whether fully funded

```
A1: "2024 Expense Calendar"

A3: "JANUARY"              B3: =SUMIFS('Expense List'!E:E,'Expense List'!C:C,"January")
A4: [List expenses]        B4: [Funded status]

A7: "FEBRUARY"             B7: =SUMIFS('Expense List'!E:E,'Expense List'!C:C,"February")
A8: [List expenses]        B8: [Funded status]

... (Continue for all 12 months)
```

**For each month, show:**
- Expense name
- Amount
- Funded status (✅ or ⚠️)

**Conditional Formatting:**
- Highlight months where expenses are due within 30 days and not fully funded

---

### Tab 7: Instructions
**Purpose:** User guide

**Content:**

```markdown
# How to Use Your Annual Expense Planner

Stop being surprised by "unexpected" expenses! This planner helps you save throughout the year for expenses you KNOW are coming.

## Getting Started

### Step 1: Make Your Copy
1. File → Make a Copy
2. Save to Google Drive
3. Rename to "2024 Annual Expenses" (or current year)

### Step 2: List Your Annual Expenses
1. Go to "Expense List" tab
2. Think about all the expenses that DON'T happen every month:
   - **Insurance**: Car, home, life (if paid annually/semi-annually)
   - **Taxes**: Property tax, vehicle registration
   - **HOA fees** (if paid annually or semi-annually)
   - **Holidays**: Christmas, birthdays
   - **Subscriptions**: Amazon Prime, Costco membership, software
   - **Car maintenance**: Inspections, tire rotation
   - **Home maintenance**: HVAC service, gutter cleaning
   - **School expenses**: Supplies, fees, sports
3. For each expense, enter:
   - Name
   - Category
   - Due month
   - Amount

### Step 3: Calculate Monthly Savings
1. Go to "Monthly Plan" tab
2. See how much to save each month
3. Set up automatic transfer for that amount to a separate savings account

### Step 4: Log Your Savings
1. Go to "Savings Log" tab
2. Each month, log your contribution
3. Specify which expense(s) you're saving for
4. Or put into "General Annual Expense Fund"

### Step 5: Track Payments
1. When you actually pay an expense, go to "Payment Tracker"
2. Log the date, amount, and confirmation number
3. This creates a record for next year

### Step 6: Review Progress
1. Check "Dashboard" weekly or monthly
2. See overall progress
3. Check "Calendar View" for upcoming expenses
4. Adjust savings if needed

## How This Saves You Money

💰 **No more "emergency" credit card charges**
- You have the money saved when bills are due
- No interest charges

💰 **Better budgeting**
- Know exactly how much to save each month
- No surprises

💰 **Possible discounts**
- Some insurance companies give discounts for paying in full
- You can afford to pay in full because you saved for it!

## Pro Tips

✅ **Separate account**: Keep annual expense money in a separate savings account so you don't accidentally spend it

✅ **Automate**: Set up automatic monthly transfers

✅ **Add buffer**: Add 10% to your total for unexpected expenses

✅ **Review annually**: At year-end, review what expenses actually happened and update for next year

✅ **Start mid-year**: If you start this mid-year, prioritize saving for expenses due soonest

## Common Expenses to Include

**Insurance:**
- Car insurance (if paid semi-annually or annually)
- Home/renters insurance
- Life insurance
- Health insurance deductible

**Taxes & Fees:**
- Property tax
- Vehicle registration
- HOA fees
- Tax preparation fees

**Holidays & Events:**
- Christmas gifts
- Birthday gifts
- Anniversary
- Valentine's Day
- Mother's/Father's Day

**Home:**
- HVAC maintenance
- Pest control (annual)
- Gutter cleaning
- Chimney sweep

**Auto:**
- Vehicle inspection
- Oil changes (budget for 4-6 per year)
- Tire rotation

**Memberships:**
- Amazon Prime
- Costco/Sam's Club
- Gym membership (if paid annually)
- Streaming services (if paid annually)

**Other:**
- Kids' sports fees
- School supplies
- Pet expenses (vet checkup, flea/tick meds)

## Dealing with the Unexpected

Even with planning, surprises happen:

1. **Add a buffer category**: Include "Unexpected Annual Expenses" for $200-500
2. **Adjust as you go**: If you miss an expense, add it and adjust your monthly savings
3. **Learn from last year**: Look at last year's spending for ideas

## First Year vs. Ongoing

**First Year:**
- You might not have everything saved in time
- That's okay! Start now and you'll be ahead next year
- Prioritize expenses due soonest

**Ongoing:**
- Much easier!
- You have 12 full months to save
- Just keep up the monthly contributions

## Need Help?

Email: support@budgetbuddytemplates.com

---

**By planning for annual expenses, you eliminate financial surprises and reduce stress. You've got this! 💪**
```

---

## Technical Specifications

### Key Formulas
- SUM, SUMIF, SUMIFS for calculations
- Date-based filtering
- Progress percentages
- Conditional status messages

### Data Validation
- Category dropdowns
- Month dropdowns
- Expense name dropdowns (dynamic from Expense List)
- Payment method dropdowns

### Conditional Formatting
1. Progress indicators (red/yellow/green)
2. Upcoming due dates (highlight if <60 days)
3. Funded vs not funded status
4. On track vs behind on monthly savings

### Cell Protection
- Protect formula cells
- Allow editing: Expense details, savings amounts, dates

---

## File Delivery
- Format: Google Sheets
- Size: <1 MB
- Permissions: Anyone with link can copy
