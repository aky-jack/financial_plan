from backend.budget import budget_breakdown

def test_budget_basic():
    income = 3000
    expenses = {"rent": 1000, "food": 400, "transport": 150}
    result = budget_breakdown(income, expenses)
    assert result["surplus"] == 1450
    assert round(result["expense_share"]["rent"], 2) == 33.33