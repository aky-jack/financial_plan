import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

def generate_training_data(n=200):
    """Synthetic dataset: income, expenses, savings_rate → months_to_goal"""
    import numpy as np
    data = []
    for _ in range(n):
        income = np.random.randint(2000, 8000)
        expenses = np.random.randint(1000, income)
        savings_rate = (income - expenses) / income
        target = np.random.randint(5000, 50000)
        monthly_savings = income - expenses
        months_to_goal = target / monthly_savings if monthly_savings > 0 else 999
        data.append([income, expenses, savings_rate, target, months_to_goal])
    return pd.DataFrame(data, columns=["income","expenses","savings_rate","target","months_to_goal"])

def train_model(df):
    X = df[["income","expenses","savings_rate","target"]]
    y = df["months_to_goal"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
    model = LinearRegression()
    model.fit(X_train, y_train)
    return model

def predict_months_to_goal(model, income, expenses, savings_rate, target):
    X = [[income, expenses, savings_rate, target]]
    return model.predict(X)[0]