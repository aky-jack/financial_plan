from backend.advisor import advisor_rules

def test_advisor_rules():
    income = 3000
    expenses = {"rent": 1200, "food": 1000}
    surplus = -200
    suggestions = advisor_rules(income, expenses, surplus, 40, 24)
    assert any("expenses exceed income" in s for s in suggestions)