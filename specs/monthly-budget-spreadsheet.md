# Monthly Budget Spreadsheet - Product Specification

## Overview
A comprehensive monthly budgeting tool that helps users track income, expenses, and savings goals. Perfect for individuals and families who want to take control of their finances.

## Tab Structure

### Tab 1: Overview (Dashboard)
**Purpose:** Visual summary of the current month's budget status

**Key Elements:**
- Month/Year selector (dropdown or manual entry)
- Total Income (pulled from Income tab)
- Total Expenses (pulled from Expenses tab)
- Remaining Budget (Income - Expenses)
- Savings Rate percentage
- Budget vs Actual comparison chart

**Layout:**
```
A1: "Budget Overview - [Month] [Year]"
A3: "Total Income:"          B3: =SUM(Income!B:B)
A4: "Total Expenses:"        B4: =SUM(Expenses!C:C)
A5: "Remaining:"             B5: =B3-B4
A6: "Savings Rate:"          B6: =IF(B3>0,(B5/B3),0)  [Format as %]

A8: "Budget Health:"
B8: =IF(B5>=0,"✓ On Track","⚠ Over Budget")
```

**Conditional Formatting:**
- Cell B5 (Remaining): Green if ≥0, Red if <0
- Cell B8: Green if "On Track", Red if "Over Budget"

---

### Tab 2: Income
**Purpose:** Track all sources of income for the month

**Columns:**
| Column | Header | Formula/Type | Description |
|--------|--------|--------------|-------------|
| A | Date | Date | When income was received |
| B | Source | Text | e.g., "Salary", "Freelance", "Investment" |
| C | Amount | Currency | Income amount |
| D | Notes | Text | Optional details |

**Pre-filled Categories:**
- Row 2: "Salary/Wages"
- Row 3: "Side Hustle"
- Row 4: "Investments"
- Row 5: "Other"

**Totals Row:**
```
Row 20: "TOTAL INCOME"    C20: =SUM(C2:C19)
```

**Conditional Formatting:**
- None required

---

### Tab 3: Expenses
**Purpose:** Track all expenses by category

**Columns:**
| Column | Header | Formula/Type | Description |
|--------|--------|--------------|-------------|
| A | Date | Date | When expense occurred |
| B | Category | Dropdown | Expense category |
| C | Amount | Currency | Expense amount |
| D | Description | Text | What was purchased |
| E | Budget | Currency | Budgeted amount for this category |
| F | Difference | Formula | Budget - Actual |

**Data Validation for Column B (Category):**
Dropdown list: "Housing", "Transportation", "Food", "Utilities", "Insurance", "Healthcare", "Debt Payments", "Entertainment", "Personal", "Savings", "Other"

**Formulas:**
```
F2: =E2-C2  (Copy down for all rows)
```

**Summary Section (Starting at Row 30):**
```
A30: "Category"        B30: "Budgeted"    C30: "Actual"       D30: "Difference"
A31: "Housing"         B31: [User Input]  C31: =SUMIF(B:B,"Housing",C:C)  D31: =B31-C31
A32: "Transportation"  B32: [User Input]  C32: =SUMIF(B:B,"Transportation",C:C)  D32: =B32-C32
... (repeat for all categories)

A42: "TOTAL"          B42: =SUM(B31:B41)  C42: =SUM(C31:C41)  D42: =B42-C42
```

**Conditional Formatting:**
- Column F (Difference): Green if ≥0, Red if <0
- Summary Difference column (D31:D41): Green if ≥0, Red if <0

---

### Tab 4: Savings Goals
**Purpose:** Track progress toward savings goals

**Columns:**
| Column | Header | Formula/Type | Description |
|--------|--------|--------------|-------------|
| A | Goal Name | Text | e.g., "Emergency Fund", "Vacation" |
| B | Target Amount | Currency | Total goal amount |
| C | Current Amount | Currency | Amount saved so far |
| D | Remaining | Formula | Target - Current |
| E | Progress % | Formula | Percentage complete |

**Formulas:**
```
D2: =B2-C2
E2: =IF(B2>0,C2/B2,0)  [Format as %]
```

**Conditional Formatting:**
- Column E (Progress %): 
  - Red if <25%
  - Yellow if 25-75%
  - Green if >75%

---

### Tab 5: Instructions
**Purpose:** Guide users on how to use the spreadsheet

**Content:**

```markdown
# How to Use Your Monthly Budget Spreadsheet

Welcome to your Monthly Budget Spreadsheet! This tool will help you track your income, expenses, and savings goals.

## Getting Started

### Step 1: Make a Copy
1. Go to File → Make a Copy
2. Rename it to something like "My Budget - January 2024"
3. Save it to your Google Drive

### Step 2: Set Up Your Budget (First Time Only)
1. Go to the "Expenses" tab
2. Scroll down to the Summary Section (around row 30)
3. In the "Budgeted" column, enter how much you plan to spend in each category
4. These are your monthly spending limits

### Step 3: Track Your Income
1. Go to the "Income" tab
2. Each time you receive income:
   - Enter the date
   - Enter the source (salary, side hustle, etc.)
   - Enter the amount
3. The total will calculate automatically

### Step 4: Track Your Expenses
1. Go to the "Expenses" tab
2. Each time you spend money:
   - Enter the date
   - Select a category from the dropdown
   - Enter the amount
   - Add a brief description
3. The sheet will automatically:
   - Calculate how much you've spent per category
   - Show you how much budget remains
   - Turn red if you're over budget in a category

### Step 5: Set Savings Goals
1. Go to the "Savings Goals" tab
2. Add your goals (emergency fund, vacation, etc.)
3. Enter the target amount
4. Update the current amount as you save
5. Watch your progress bar grow!

### Step 6: Check Your Overview
1. Go to the "Overview" tab
2. See your budget health at a glance:
   - Are you on track or over budget?
   - What's your savings rate?
   - How much money do you have left?

## Tips for Success

✅ **Update regularly:** Log expenses at least 2-3 times per week
✅ **Be honest:** Track EVERY expense, even small ones
✅ **Review weekly:** Check your Overview tab every Sunday
✅ **Adjust budgets:** If you're always over in one category, adjust your budget to be realistic
✅ **Celebrate wins:** When you stay on budget, acknowledge it!

## Color Codes

🟢 **Green** = Good! You're on track or under budget
🔴 **Red** = Warning! You're over budget or need attention

## Need Help?

If you have questions or find a bug, email: support@budgetbuddytemplates.com

---

**Pro Tip:** Make a copy of this spreadsheet at the start of each month. That way you have a history of your budgets!
```

---

## Technical Specifications

### Formulas Summary
- `SUM()` - Add up income, expenses, totals
- `SUMIF()` - Sum expenses by category
- `IF()` - Display messages based on conditions
- Basic arithmetic (-, /, *) for calculations

### Data Validation
- Category dropdown in Expenses tab

### Conditional Formatting Rules
1. **Remaining Budget**: Green if ≥0, Red if <0
2. **Budget Health Status**: Green for "On Track", Red for "Over Budget"
3. **Category Differences**: Green if under/on budget, Red if over
4. **Savings Progress**: Gradient from Red (0%) to Green (100%)

### Cell Protection
- Formula cells should be protected to prevent accidental edits
- Allow users to edit: Date, Amount, Description, Category, Notes fields

---

## File Delivery
- Format: Google Sheets (shareable link)
- Optional: Excel (.xlsx) version
- Size: <1 MB
- Permissions: Anyone with link can make a copy
