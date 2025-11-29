# tests/test_integration.py
import pytest
from backend.finance_engine import calculate_savings
#from financial_plan.backend.finance_engine import calculate_savings

def test_integration_savings():
    # Simulate user input from frontend
    user_input = {"income": 4000, "expenses": 2500, "savings_goal": 1000}
    
    # Call backend calculation
    result = calculate_savings(**user_input)
    
    # Verify backend returns expected values
    assert result["monthly_savings"] == 1500
    assert result["goal_met"] is True