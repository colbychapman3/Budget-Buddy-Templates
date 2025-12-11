# Emergency Fund Tracker - Product Specification

## Overview
A focused tracker to help users build their emergency fund with clear goals, progress tracking, and motivational milestones. Experts recommend 3-6 months of expenses.

## Tab Structure

### Tab 1: Dashboard
**Purpose:** Visual overview of emergency fund progress

**Layout:**
```
A1: "Emergency Fund Tracker"

A3: "Monthly Expenses:"
B3: [User Input] - Amount user spends per month

A5: "Emergency Fund Goal:"
B5: [Dropdown: "3 months", "4 months", "5 months", "6 months"]

A6: "Target Amount:"
B6: =B3*VALUE(LEFT(B5,1))  (Calculates 3-6 months of expenses)

A8: "Current Balance:"
B8: =SUM(Contributions!C:C) - SUM(Withdrawals!C:C)

A9: "Amount Remaining:"
B9: =B6-B8

A10: "Progress:"
B10: =IF(B6>0,B8/B6,0)  [Format as %]

A12: "Status:"
B12: =IF(B10>=1,"✅ FULLY FUNDED!",IF(B10>=0.5,"🟢 Halfway There!",IF(B10>=0.25,"🟡 Good Start!","🔴 Keep Going!")))

A14: "At Current Rate, Funded By:"
B14: [Calculated based on average monthly contribution]
```

**Visual Progress Bar:**
```
A16: "Progress to Goal:"
Range B16:K16: Visual progress bar using conditional formatting
- Divide into 10 cells
- Fill green based on percentage (10% per cell)
```

**Conditional Formatting:**
- Cell B8 (Current Balance): Green when >= B6
- Progress bar: Green gradient
- Status cell: Color matches emoji

---

### Tab 2: Contributions
**Purpose:** Log all deposits to emergency fund

**Columns:**
| Column | Header | Type | Description |
|--------|--------|------|-------------|
| A | Date | Date | When money was added |
| B | Source | Text | Where money came from |
| C | Amount | Currency | Deposit amount |
| D | New Balance | Formula | Running total |
| E | % to Goal | Formula | How close to target |

**Pre-filled Examples:**
```
Row 2: 1/1/2024, "Initial Deposit", $500, =C2, =C2/Dashboard!$B$6
Row 3: 1/15/2024, "Paycheck", $200, =D2+C3, =D3/Dashboard!$B$6
Row 4: 2/1/2024, "Tax Refund", $800, =D3+C4, =D4/Dashboard!$B$6
```

**Formulas:**
```
D2: =C2  (First entry)
D3: =D2+C3  (Running total)

E2: =IF(Dashboard!$B$6>0,D2/Dashboard!$B$6,0)  [Format as %]
```

**Summary:**
```
Row 20: "TOTAL CONTRIBUTED", "", =SUM(C:C), "", ""
Row 21: "Number of Deposits", "", =COUNTA(C2:C19), "", ""
Row 22: "Average Deposit", "", =AVERAGE(C2:C19), "", ""
```

**Conditional Formatting:**
- Column E: Color scale from red (0%) to green (100%)

---

### Tab 3: Withdrawals
**Purpose:** Track any emergency withdrawals (hopefully rare!)

**Columns:**
| Column | Header | Type | Description |
|--------|--------|------|-------------|
| A | Date | Date | When money was withdrawn |
| B | Emergency Reason | Text | Why you needed the money |
| C | Amount | Currency | Withdrawal amount |
| D | New Balance | Formula | Running total after withdrawal |

**Note at top:**
```
A1: "⚠️ EMERGENCY WITHDRAWALS ONLY - This fund is for true emergencies!"
```

**Examples:**
```
Row 3: 3/15/2024, "Car Repair", $450, [Calculated]
Row 4: 5/3/2024, "Medical Bill", $200, [Calculated]
```

**Formulas:**
```
D3: =Dashboard!B8  (Shows current balance after this withdrawal)
```

**Summary:**
```
Row 20: "TOTAL WITHDRAWN", "", =SUM(C:C), ""
Row 21: "Number of Emergencies", "", =COUNTA(C3:C19), ""
```

**Conditional Formatting:**
- Entire row: Light red background (to emphasize withdrawals are not ideal)

---

### Tab 4: Monthly Goals
**Purpose:** Break down the big goal into monthly targets

**Columns:**
| Column | Header | Description |
|--------|--------|-------------|
| A | Month | Month name |
| B | Goal Amount | Target contribution |
| C | Actual Amount | What was actually saved |
| D | Difference | Goal - Actual |
| E | Status | On track or not |

**Setup:**
```
Row 1: "Set your monthly savings goal to stay on track!"

Row 3: "Suggested Monthly Goal:"
Row 4: =Dashboard!$B$6/12 & " (to fully fund in 1 year)"
```

**Monthly Tracker:**
```
A6: "Month"        B6: "Goal"   C6: "Actual"   D6: "Difference"   E6: "Status"
A7: "January"      B7: [Input]  C7: =SUMIFS(Contributions!C:C, Contributions!A:A, ">="&DATE(2024,1,1), Contributions!A:A, "<="&DATE(2024,1,31))
D7: =C7-B7
E7: =IF(D7>=0,"✅ Hit Goal!","❌ Missed by " & TEXT(ABS(D7),"$#,##0"))
```

**Summary:**
```
Row 18: "TOTALS", =SUM(B7:B17), =SUM(C7:C17), =SUM(D7:D17), ""
Row 19: "Months on Track:", =COUNTIF(E7:E17,"✅*")
```

**Conditional Formatting:**
- Column D: Green if ≥0, Red if <0
- Column E: Green for ✅, Red for ❌

---

### Tab 5: Milestones
**Purpose:** Celebrate progress with motivational milestones

**Layout:**
```
A1: "Celebrate Your Progress! 🎉"

Milestone structure:
A3: "🎯 MILESTONE"              B3: "TARGET"    C3: "STATUS"    D3: "DATE ACHIEVED"

A4: "First $100"               B4: $100        C4: [Formula]   D4: [Formula]
A5: "First $500"               B5: $500        C5: [Formula]   D5: [Formula]
A6: "First $1,000"             B6: $1,000      C6: [Formula]   D6: [Formula]
A7: "25% to Goal"              B7: =Dashboard!$B$6*0.25  C7: [Formula]  D7: [Formula]
A8: "$5,000 Saved"             B8: $5,000      C8: [Formula]   D8: [Formula]
A9: "Halfway There! (50%)"     B9: =Dashboard!$B$6*0.5   C9: [Formula]  D9: [Formula]
A10: "75% to Goal"             B10: =Dashboard!$B$6*0.75  C10: [Formula]  D10: [Formula]
A11: "$10,000 Saved"           B11: $10,000    C11: [Formula]  D11: [Formula]
A12: "FULLY FUNDED! 🎊"         B12: =Dashboard!$B$6  C12: [Formula]  D12: [Formula]
```

**Formulas:**
```
C4: =IF(Dashboard!$B$8>=B4,"✅ COMPLETE","🎯 "&TEXT((B4-Dashboard!$B$8)/B4,"0%")&" to go")

D4: =IF(Dashboard!$B$8>=B4, INDEX(Contributions!A:A,MATCH(TRUE,Contributions!D:D>=B4,0)), "")
(Shows date when milestone was achieved)
```

**Conditional Formatting:**
- Row highlighting: Green background when Status = "✅ COMPLETE"

---

### Tab 6: Savings Strategies
**Purpose:** Tips and ideas to boost emergency fund savings

**Content:**

```markdown
A1: "💡 IDEAS TO BOOST YOUR EMERGENCY FUND"

A3: "AUTOMATIC SAVINGS"
A4: "✓ Set up auto-transfer from checking to savings on payday"
A5: "✓ Start with just $25-50 per paycheck if that's all you can do"
A6: "✓ Increase by $10-25 every few months"

A8: "FOUND MONEY"
A9: "✓ Tax refunds → emergency fund"
A10: "✓ Work bonuses → emergency fund"
A11: "✓ Birthday money → emergency fund"
A12: "✓ Rebates and cashback → emergency fund"

A14: "SPENDING CUTS"
A15: "✓ Cancel 1-2 unused subscriptions"
A16: "✓ Pack lunch 2x per week instead of eating out"
A17: "✓ Make coffee at home"
A18: "✓ Wait 24 hours before non-essential purchases"

A20: "SIDE INCOME"
A21: "✓ Sell items you don't use"
A22: "✓ Freelance your skills"
A23: "✓ Part-time gig for 3-6 months"

A25: "MONEY CHALLENGES"
A26: "✓ 52-Week Challenge: Save $1 week 1, $2 week 2, etc. = $1,378/year"
A27: "✓ Round-Up Challenge: Round up every purchase and save the difference"
A28: "✓ No-Spend Challenge: Pick one category to not spend on for a month"

A30: "ACCOUNT TIPS"
A31: "✓ Keep emergency fund in a separate HIGH-YIELD savings account"
A32: "✓ Make it not TOO easy to access (different bank = less temptation)"
A33: "✓ But still accessible for real emergencies"
```

---

### Tab 7: Instructions
**Purpose:** User guide

**Content:**

```markdown
# How to Use Your Emergency Fund Tracker

An emergency fund is money set aside for unexpected expenses: job loss, car repairs, medical bills, etc. This tracker helps you build yours!

## Getting Started

### Step 1: Make Your Copy
1. File → Make a Copy
2. Save to Google Drive
3. Rename to "My Emergency Fund"

### Step 2: Set Your Goal
1. Go to "Dashboard" tab
2. In cell B3, enter your average monthly expenses
   - Add up: rent, food, utilities, insurance, minimums on debts, etc.
   - Don't know? Estimate $2,500-3,500 for starters
3. In cell B5, choose your goal: 3, 4, 5, or 6 months
   - Start with 3 months if you're new to saving
   - Aim for 6 months if you have variable income
4. The target amount will calculate automatically!

### Step 3: Log Your Contributions
1. Go to "Contributions" tab
2. Every time you add money:
   - Enter the date
   - Enter where it came from
   - Enter the amount
3. Watch your progress grow!

### Step 4: Set Monthly Goals
1. Go to "Monthly Goals" tab
2. Decide how much you want to save each month
3. The sheet will track if you hit your goals

### Step 5: Track Your Progress
1. Check "Dashboard" regularly to see:
   - How much you've saved
   - What percentage to goal you've reached
   - When you'll be fully funded
2. Celebrate milestones in the "Milestones" tab!

## When to Use Your Emergency Fund

✅ **YES - These are emergencies:**
- Job loss or reduced income
- Major car repairs needed for work
- Essential home repairs (roof leak, broken furnace)
- Medical expenses not covered by insurance
- Emergency travel (family emergency)

❌ **NO - These are NOT emergencies:**
- Vacation
- New phone or laptop (unless old one died and needed for work)
- Holiday shopping
- Regular car maintenance (should budget for this)
- Sale or "good deal"

## What Counts as "Fully Funded"?

**3 Months**: Good starting point, covers many emergencies
**6 Months**: Ideal for most people
**9-12 Months**: If you:
- Are self-employed
- Work in unstable industry
- Are the sole income for family
- Have health issues

## Tips for Success

✅ **Automate it**: Set up automatic transfers
✅ **Start small**: Even $25/month is progress
✅ **Keep it separate**: Different account = less temptation
✅ **High-yield account**: Earn interest while you save
✅ **Replace what you use**: If you withdraw, prioritize rebuilding it

## FAQs

**Q: Should I save for emergency fund or pay off debt?**
A: Save $1,000 emergency fund first, then focus on debt, then build full emergency fund.

**Q: Where should I keep my emergency fund?**
A: High-yield savings account. Accessible but not TOO convenient.

**Q: What if I have an emergency but fund isn't fully funded?**
A: Use what you have, then rebuild. It's still better than going into debt!

**Q: Can I invest my emergency fund?**
A: No. Keep it in savings. You need it liquid and safe, not subject to market swings.

## Need Help?

Email: support@budgetbuddytemplates.com

---

**Building an emergency fund is one of the best things you can do for your financial security. You've got this! 💪**
```

---

## Technical Specifications

### Key Formulas
- SUM() for totals
- SUMIFS() for date-range contributions
- Running balance calculations
- Percentage progress calculations
- INDEX/MATCH for milestone dates

### Data Validation
- Goal dropdown (3-6 months)

### Conditional Formatting
1. Progress bars
2. Status colors (green/yellow/red)
3. Milestone highlighting
4. Withdrawal row highlighting

### Cell Protection
- Protect formulas
- Allow editing: Amounts, dates, descriptions

---

## File Delivery
- Format: Google Sheets
- Size: <500 KB
- Permissions: Anyone with link can copy
