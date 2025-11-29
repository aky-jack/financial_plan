# tests/test_finance_engine.py
import pytest
#from backend.finance_engine import calculate_savings
# tests/test_finance_engine.py
from financial_plan.backend.finance_engine import calculate_savings

def test_calculate_savings():
    result = calculate_savings(income=5000, expenses=3000, savings_goal=1000)
    assert result["monthly_savings"] == 2000
    assert result["goal_met"] is True