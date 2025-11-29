from backend.savings import forecast_savings

def test_savings_forecast_chart_data():
    forecast = forecast_savings(0, 500, 0.05, 12)
    assert len(forecast["nominal"]) == 12
    assert forecast["nominal"][-1] > forecast["nominal"][0]