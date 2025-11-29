# backend/budget.py
def compute_expense_total(expenses: dict) -> float:
    return sum(expenses.values())

def budget_breakdown(income: float, expenses: dict) -> dict:
    total = compute_expense_total(expenses)
    surplus = income - total

    # Avoid division by zero
    if income > 0:
        breakdown = {k: round(v / income * 100, 2) for k, v in expenses.items()}
    else:
        breakdown = {k: 0.0 for k in expenses}  # all shares = 0 if no income

    return {
        "surplus": surplus,
        "expenses_total": total,
        "expense_share": breakdown
    }