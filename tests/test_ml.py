from backend.ml import generate_training_data, train_model, predict_months_to_goal

def test_ml_prediction():
    df = generate_training_data(50)
    model = train_model(df)
    pred = predict_months_to_goal(model, 4000, 2500, 0.375, 12000)
    assert pred > 0