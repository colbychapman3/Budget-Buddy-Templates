# Debt Payoff Calculator - Product Specification

## Overview
A powerful tool to help users create a debt payoff plan using either the Snowball (smallest balance first) or Avalanche (highest interest first) method. Shows payoff timeline and interest savings.

## Tab Structure

### Tab 1: Dashboard
**Purpose:** Summary of debt situation and payoff strategy

**Key Metrics Display:**
```
A1: "Debt Payoff Calculator"

A3: "Total Debt:"              B3: =SUM('Debt List'!D:D)
A4: "Total Monthly Payment:"   B4: =SUM('Debt List'!E:E)
A5: "Payoff Strategy:"         B5: [Dropdown: "Snowball" or "Avalanche"]
A6: "Extra Payment Amount:"    B6: [User Input] (Amount to add beyond minimums)

A8: "Estimated Payoff Date:"   B8: [Calculated from Payoff Schedule]
A9: "Total Interest Paid:"     B9: [Calculated from Payoff Schedule]
A10: "Months to Freedom:"      B10: [Calculated]
```

**Progress Bar:**
```
A12: "Debt-Free Progress:"
B12: Visual progress bar (using conditional formatting)
C12: =TEXT((B3-Current_Total)/B3,"0%") & " Complete"
```

**Conditional Formatting:**
- Progress bar: Green gradient based on percentage paid off

---

### Tab 2: Debt List
**Purpose:** Input all debts with details

**Columns:**
| Column | Header | Type | Description |
|--------|--------|------|-------------|
| A | Debt Name | Text | e.g., "Credit Card 1", "Car Loan" |
| B | Type | Dropdown | "Credit Card", "Student Loan", "Car Loan", "Personal Loan", "Other" |
| C | Interest Rate (%) | Number | Annual interest rate |
| D | Current Balance | Currency | Amount owed |
| E | Minimum Payment | Currency | Required monthly payment |
| F | Payoff Priority | Formula | Auto-calculated based on strategy |

**Sample Data (Pre-filled for example):**
```
Row 2: "Credit Card 1", "Credit Card", 18.99%, $3,500, $105
Row 3: "Car Loan", "Car Loan", 4.5%, $12,000, $350
Row 4: "Student Loan", "Student Loan", 6.8%, $8,500, $125
```

**Formulas:**
```
F2: =IF(Dashboard!$B$5="Snowball", RANK(D2,$D:$D,1), RANK(C2,$C:$C,0))
(This ranks debts by balance for Snowball, or by interest rate for Avalanche)
```

**Data Validation:**
- Column B: Dropdown with debt types

**Summary Row:**
```
Row 10: "TOTAL", "", "", =SUM(D2:D9), =SUM(E2:E9), ""
```

---

### Tab 3: Payoff Schedule
**Purpose:** Month-by-month breakdown of debt payoff

**Columns:**
| Column | Header | Description |
|--------|--------|-------------|
| A | Month | Month number (1, 2, 3...) |
| B | Date | Actual date |
| C | [Debt 1 Name] | Balance remaining |
| D | [Debt 2 Name] | Balance remaining |
| E | [Debt 3 Name] | Balance remaining |
| F | Total Remaining | Sum of all debts |
| G | Total Payment | Amount paid this month |
| H | Interest Paid | Interest for this month |

**Logic:**
- Dynamically creates columns for each debt from "Debt List"
- Calculates payment allocation based on selected strategy
- Shows snowball effect as debts are paid off
- Stops when all debts reach $0

**Key Formulas (Simplified):**
```
# Month 1, Debt 1 Balance
C2: ='Debt List'!D2

# Month 2, Debt 1 Balance
C3: =MAX(0, C2 - Payment_Allocated_To_Debt1 + (C2 * 'Debt List'!C2/12))
(Previous balance - payment + interest)

# Total Payment
G2: ='Debt List'!$E$10 + Dashboard!$B$6
(Sum of minimums + extra payment)

# Interest Paid
H2: =SUM(C2*'Debt List'!C2/12, D2*'Debt List'!C3/12, ...)
```

**Note:** This is complex logic. The actual implementation should:
1. Pay minimum on all debts
2. Apply extra payment to highest priority debt (based on strategy)
3. When a debt is paid off, add its minimum to extra payment (snowball effect)
4. Continue until all debts = $0

**Conditional Formatting:**
- Debt columns: Grey out when balance = $0
- Total Remaining: Green gradient as it decreases

---

### Tab 4: Comparison
**Purpose:** Compare Snowball vs Avalanche methods

**Layout:**
```
A1: "Method Comparison"

A3: "Method"              B3: "Snowball"    C3: "Avalanche"
A4: "Total Interest"      B4: [Calculate]   C4: [Calculate]
A5: "Months to Payoff"    B5: [Calculate]   C5: [Calculate]
A6: "First Debt Paid"     B6: [Debt Name]   C6: [Debt Name]
A7: "Last Debt Paid"      B7: [Debt Name]   C7: [Debt Name]

A9: "Interest Savings (Avalanche vs Snowball):"
B9: =B4-C4

A11: "Recommendation:"
B11: =IF(B9>100, "Use Avalanche to save $" & TEXT(B9,"#,##0") & " in interest!", "Use Snowball for psychological wins!")
```

**Conditional Formatting:**
- Highlight the method with lower interest in green

---

### Tab 5: Milestones
**Purpose:** Celebrate progress with key milestones

**Columns:**
| Column | Header | Description |
|--------|--------|-------------|
| A | Milestone | Description of achievement |
| B | Target Date | When this will happen |
| C | Amount Paid | Total paid by this point |
| D | Status | "🎯 Upcoming" or "✅ Complete" |

**Pre-filled Milestones:**
```
Row 2: "First $1,000 Paid", [Calculated Date], $1,000, [Status]
Row 3: "10% of Debt Eliminated", [Calculated Date], [10% of total], [Status]
Row 4: "First Debt Paid Off!", [Calculated Date], [Amount], [Status]
Row 5: "Halfway There (50%)", [Calculated Date], [50% of total], [Status]
Row 6: "Final Debt Paid - DEBT FREE!", [Calculated Date], [Total], [Status]
```

**Formulas:**
```
B2: =INDEX('Payoff Schedule'!B:B, MATCH(1000, 'Payoff Schedule'!G:G, 1))
(Find the date when cumulative payments reach milestone)

D2: =IF(TODAY()>=B2, "✅ Complete", "🎯 Upcoming")
```

---

### Tab 6: Instructions
**Purpose:** User guide

**Content:**

```markdown
# How to Use Your Debt Payoff Calculator

This calculator will help you create a realistic plan to become debt-free and see exactly when you'll make your final payment!

## Getting Started

### Step 1: Make Your Copy
1. File → Make a Copy
2. Save to your Google Drive
3. Rename it "My Debt Payoff Plan"

### Step 2: Enter Your Debts
1. Go to the "Debt List" tab
2. For each debt, enter:
   - **Debt Name** (e.g., "Visa Card", "Car Payment")
   - **Type** (select from dropdown)
   - **Interest Rate** (find this on your statement)
   - **Current Balance** (how much you owe)
   - **Minimum Payment** (required monthly payment)
3. The spreadsheet will automatically total everything

### Step 3: Choose Your Strategy
1. Go to the "Dashboard" tab
2. In cell B5, choose:
   - **Snowball**: Pay smallest debts first (good for motivation!)
   - **Avalanche**: Pay highest interest first (saves the most money)
3. Not sure? Check the "Comparison" tab to see which saves more

### Step 4: Add Extra Payments
1. In cell B6, enter any extra amount you can pay beyond minimums
2. Even $25-50 extra per month makes a HUGE difference!
3. Watch your payoff date move closer!

### Step 5: Review Your Plan
1. Check "Dashboard" for your debt-free date
2. Look at "Payoff Schedule" to see month-by-month progress
3. Visit "Milestones" to see upcoming celebrations

## Understanding Your Results

### Dashboard Tab
- **Total Debt**: Everything you owe right now
- **Payoff Date**: When you'll be debt-free (if you stick to the plan)
- **Total Interest**: How much extra you'll pay in interest

### Payoff Schedule Tab
- Shows every month until debt-free
- Watch balances shrink each month
- See the "snowball effect" as debts get paid off

### Comparison Tab
- Compare Snowball vs Avalanche
- See how much money you can save with Avalanche
- Or see how much faster you'll get wins with Snowball

## The Snowball Effect 🎯

As you pay off each debt:
1. That debt's minimum payment becomes free
2. We add it to your extra payment
3. You attack the next debt with MORE money
4. Each debt gets paid faster than the last
5. It's like a snowball rolling downhill!

## Tips for Success

✅ **Be realistic:** Only commit to extra payments you can sustain
✅ **Update monthly:** Change balances as they decrease
✅ **Celebrate milestones:** Check off achievements in the Milestones tab
✅ **Stay motivated:** Print your payoff date and put it somewhere visible
✅ **Avoid new debt:** Don't add new charges while paying off

## What If Situations

**What if I get a bonus or tax refund?**
- Add it as a one-time extra payment
- Update your balances
- Watch your payoff date jump forward!

**What if I can't make the minimum payments?**
- Contact your creditors to discuss options
- Consider credit counseling (non-profit)
- Don't ignore it - they may work with you

**What if interest rates change?**
- Update the Interest Rate column
- The schedule will recalculate automatically

## Need Help?

Email: support@budgetbuddytemplates.com

---

**You've got this! Thousands of people have used debt payoff plans to become debt-free. You can too! 💪**
```

---

## Technical Specifications

### Complex Formulas Needed
- RANK() for priority sorting
- INDEX/MATCH for dynamic lookups
- Conditional payment allocation logic
- Interest calculations (Balance × Rate ÷ 12)
- Cumulative payment tracking

### Data Validation
- Strategy dropdown (Snowball/Avalanche)
- Debt type dropdown

### Conditional Formatting
1. Progress bars with gradient
2. Paid-off debts greyed out
3. Highlight recommended strategy

### Cell Protection
- Protect formula cells
- Allow editing: Debt inputs, strategy selection, extra payment amount

---

## File Delivery
- Format: Google Sheets
- Optional: Excel version
- Size: <1 MB
- Permissions: Anyone with link can copy
