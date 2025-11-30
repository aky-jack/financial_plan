import streamlit as st
import pandas as pd
import plotly.express as px

from backend.budget import budget_breakdown
from backend.savings import forecast_savings
from backend.debt import simulate_snowball, simulate_avalanche
from backend.ml import generate_training_data, train_model, predict_months_to_goal
from backend.advisor import advisor_rules

import os
from dotenv import load_dotenv
import openai

# Load environment variables
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def ask_ai(prompt: str) -> str:
    """Query external AI model for advice."""
    response = openai.ChatCompletion.create(
        model="gpt-4o",   # or another model you prefer
        messages=[{"role": "user", "content": prompt}],
        max_tokens=300
    )
    return response.choices[0].message["content"]

# ---------------- PAGE SETUP ----------------
st.set_page_config(page_title="Finance Assistant", layout="wide")
st.header("💰 Finance Planning Assistant")

# ---------------- CACHE WRAPPERS ----------------
@st.cache_data
def cached_training_data():
    return generate_training_data()

@st.cache_resource
def cached_model(df):
    return train_model(df)


# Set page layout
st.set_page_config(layout="wide")

# --- Create two columns: left for navigation, right for display ---
nav_col, content_col = st.columns([1, 3])

with nav_col:
    #st.title("Options")
    choice = st.radio("Options:", ["Budget", "Savings", "Debt", "AI Advisor"])

with content_col:
    #st.title(choice)

    if choice == "Budget":
        st.subheader("📊 Budget Overview")

        income = st.number_input("Monthly Income", min_value=0, value=3000)
        st.session_state["income"] = income
        
        expenses = {}
        for cat in ["Rent", "Utilities", "Food", "Transport", "Entertainment", "Misc"]:
            expenses[cat.lower()] = st.number_input(cat, min_value=0, value=500)

        st.session_state["expenses"] = expenses

        #st.title(expenses)
        result = budget_breakdown(income, expenses)
        st.session_state["result"] = result
        st.metric("Surplus", f"{result['surplus']} €")

        # Expense breakdown chart
        if result["expense_share"]:
            df_expenses = pd.DataFrame({
                "Category": list(result["expense_share"].keys()),
                "Share (%)": list(result["expense_share"].values())
            })
            fig_expenses = px.pie(df_expenses, names="Category", values="Share (%)",
                                title="Expense Breakdown as % of Income")
            st.plotly_chart(fig_expenses, use_container_width=True)

    elif choice == "Savings":
        st.subheader("📈 Savings Forecast")
        goal = st.number_input("Monthly Savings Contribution", min_value=0, value=500)
        months = st.slider("Months to Forecast", 1, 60, 24)

        forecast = forecast_savings(0, goal, 0.05, months)
        df_savings = pd.DataFrame({
            "Month": list(range(1, months + 1)),
            "Nominal Savings": forecast["nominal"],
            "Real Savings": forecast["real"]
        })
        fig_savings = px.line(df_savings, x="Month", y=["Nominal Savings", "Real Savings"],
                            title="Savings Growth vs. Goal")
        st.plotly_chart(fig_savings, use_container_width=True,)

    elif choice == "Debt":
        st.subheader("📉 Debt Payoff Simulation")
        debts = []
        num_debts = st.number_input("Number of debts", min_value=0, value=1)

        for i in range(num_debts):
            name = st.text_input(f"Debt {i+1} name", value=f"Debt{i+1}")
            balance = st.number_input(f"{name} balance", min_value=0, value=1000)
            apr = st.number_input(f"{name} APR (%)", min_value=0.0, value=12.0) / 100
            min_payment = st.number_input(f"{name} minimum payment", min_value=0, value=100)
            debts.append({"name": name, "balance": balance, "apr": apr, "min_payment": min_payment})

        strategy = st.radio("Choose payoff strategy", ["Snowball", "Avalanche"])
        extra = st.number_input("Extra monthly payment", min_value=0, value=0)

        if st.button("Simulate"):
            results = simulate_snowball(debts, extra) if strategy == "Snowball" else simulate_avalanche(debts, extra)
            # Expect results to be a dict {debt_name: schedule}
            for debt_name, schedule in results.items():
                df = pd.DataFrame(schedule)
                fig = px.line(df, x="month", y="balance", title=f"{debt_name} payoff timeline")
                st.plotly_chart(fig, use_container_width=True)

    elif choice == "AI Advisor":
        st.subheader("🤖 AI Predictions & Advisor")

        # --- ML prediction ---
        df = cached_training_data()
        model = cached_model(df)

        target_amount = st.number_input("Savings Goal Amount", min_value=0, value=10000)
        target_months = st.slider("Desired timeframe (months)", 1, 60, 24)

        result = st.session_state["result"]
        surplus = result.get("surplus", 0)
        expenses_total = result.get("expenses_total", 0)

        income = st.session_state["income"]
        savings_rate = surplus / income if income > 0 else 0

        if income > 0:
            predicted_months = predict_months_to_goal(model, income, expenses_total, savings_rate, target_amount)
            st.metric("Predicted Months to Goal", f"{predicted_months:.1f}")
        else:
            st.warning("Income is zero — predictions may not be meaningful.")
            predicted_months = None

        # --- Rule-based advisor ---
        expenses = st.session_state["expenses"]
        suggestions = advisor_rules(income, expenses, surplus, predicted_months or 0, target_months)
        for s in suggestions:
            st.info(s) 

        # --- External AI advisor ---
        st.subheader("Ask the AI Advisor")
        user_question = st.text_area("Type your question here:")
        if st.button("Get AI Answer"):
            if user_question.strip():
                ai_answer = ask_ai(user_question)
                st.success(ai_answer)        
