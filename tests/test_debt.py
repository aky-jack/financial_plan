from backend.debt import amortization_schedule

def test_amortization_basic():
    schedule = amortization_schedule(balance=1200, apr=0.12, payment=100)
    assert schedule[-1]["balance"] == 0
    assert len(schedule) <= 13  # should be paid off in ~12-13 months