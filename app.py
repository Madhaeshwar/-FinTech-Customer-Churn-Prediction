import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

# Application title
st.title("FinTech Customer Churn Prediction")

# Application description
st.write(
    "Predict customer churn probability, "
    "identify customer risk levels, and "
    "view business insights."
)
# Load trained machine learning model
model = joblib.load(
    "models/logistic_regression_model.pkl"
)

# Load optimized prediction threshold
threshold = joblib.load(
    "models/best_threshold.pkl"
)

st.success("Machine Learning Model Loaded Successfully!")

# Customer input section
st.header("Enter Customer Details")

with st.form("customer_form"):

    age = st.number_input(
        "Age",
        min_value=18,
        max_value=100,
        value=35
    )

    region = st.selectbox(
        "Region",
        ["Metro", "Tier 2", "Tier 1", "Rural"]
    )

    employment_type = st.selectbox(
        "Employment Type",
        ["Salaried", "Self-employed", "Gig/Contract",
         "Unemployed", "Student"]
    )

    annual_income_inr = st.number_input(
        "Annual Income (INR)",
        min_value=0.0,
        value=50000.0
    )

    account_tenure_months = st.number_input(
        "Account Tenure (Months)",
        min_value=1,
        max_value=72,
        value=24
    )

    app_plan = st.selectbox(
        "App Plan",
        ["Basic", "Plus", "Premium"]
    )

    monthly_transactions = st.number_input(
        "Monthly Transactions",
        min_value=0,
        max_value=1000,
        value=8
    )

    monthly_spend_inr = st.number_input(
        "Monthly Spending (INR)",
        min_value=0.0,
        value=800.0
    )

    average_balance_inr = st.number_input(
        "Average Balance (INR)",
        min_value=0.0,
        value=9000.0
    )

    failed_payments_6m = st.number_input(
        "Failed Payments (Last 6 Months)",
        min_value=0,
        max_value=100,
        value=0
    )

    support_tickets_6m = st.number_input(
        "Support Tickets (Last 6 Months)",
        min_value=0,
        max_value=100,
        value=0
    )

    days_since_last_login = st.number_input(
        "Days Since Last Login",
        min_value=0,
        max_value=365,
        value=5
    )

    has_savings_goal = st.selectbox(
        "Has Savings Goal?",
        [0, 1],
        format_func=lambda x: "Yes" if x == 1 else "No"
    )

    auto_save_enabled = st.selectbox(
        "Auto Save Enabled?",
        [0, 1],
        format_func=lambda x: "Yes" if x == 1 else "No"
    )

    submit_button = st.form_submit_button(
        "Predict Churn"
    )
# Predict customer churn
if submit_button:

    # Create a DataFrame from customer inputs
    customer_data = pd.DataFrame({
        "age": [age],
        "region": [region],
        "employment_type": [employment_type],
        "annual_income_inr": [annual_income_inr],
        "account_tenure_months": [account_tenure_months],
        "app_plan": [app_plan],
        "monthly_transactions": [monthly_transactions],
        "monthly_spend_inr": [monthly_spend_inr],
        "average_balance_inr": [average_balance_inr],
        "failed_payments_6m": [failed_payments_6m],
        "support_tickets_6m": [support_tickets_6m],
        "days_since_last_login": [days_since_last_login],
        "has_savings_goal": [has_savings_goal],
        "auto_save_enabled": [auto_save_enabled]
    })

    # Calculate churn probability
    churn_probability = model.predict_proba(
        customer_data
    )[0][1]

    # Predict churn status
    if churn_probability >= threshold:
        prediction = "Likely to Churn"
    else:
        prediction = "Not Likely to Churn"

    # Classify customer risk
    if churn_probability >= 0.75:
        risk_category = "High Risk"
    elif churn_probability >= 0.25:
        risk_category = "Medium Risk"
    else:
        risk_category = "Low Risk"

    # Display prediction results
    st.subheader("Customer Churn Prediction")

    st.metric(
        "Churn Probability",
        f"{churn_probability * 100:.2f}%"
    )

    st.write("**Prediction:**", prediction)
    st.write("**Customer Risk Category:**", risk_category)

# Customer Risk Report
st.header("Customer Risk Report")

# Load customer prediction report
report = pd.read_csv(
    "reports/customer_churn_predictions.csv"
)

# Display total customers
st.metric(
    "Total Customers",
    len(report)
)

# Display risk category counts
risk_counts = report["risk_category"].value_counts()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Low Risk", risk_counts.get("Low", 0))

with col2:
    st.metric("Medium Risk", risk_counts.get("Medium", 0))

with col3:
    st.metric("High Risk", risk_counts.get("High", 0))

# Display customer records
st.subheader("Customer Prediction Details")

st.dataframe(report)

# Download customer report
csv_file = report.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Customer Risk Report",
    data=csv_file,
    file_name="customer_churn_predictions.csv",
    mime="text/csv"
)
# Business Insights Section
st.header("Business Insights and Recommendations")

st.subheader("Important Factors Associated with Churn")

# Create business insights data
insights = pd.DataFrame({
    "Factor": [
        "Failed Payments",
        "Support Tickets",
        "Days Since Last Login",
        "Account Tenure"
    ],
    "Churned Customers": [
        0.888980,
        0.989200,
        13.017206,
        27.412400
    ],
    "Non-Churned Customers": [
        0.357683,
        0.548147,
        10.985689,
        36.937316
    ]
})

st.dataframe(insights, use_container_width=True)
st.subheader("Customer Retention Recommendations")

st.write("**1. High Risk Customers**")
st.write(
    "Contact high-risk customers immediately, "
    "understand their problems, and provide personalized offers."
)

st.write("**2. Medium Risk Customers**")
st.write(
    "Send engagement notifications, savings reminders, "
    "and encourage regular account activity."
)

st.write("**3. Low Risk Customers**")
st.write(
    "Maintain customer satisfaction through loyalty rewards "
    "and regular engagement campaigns."
)

st.write("**4. Payment Problems**")
st.write(
    "Send payment reminders and provide assistance "
    "to customers experiencing failed payments."
)

st.write("**5. Customer Support**")
st.write(
    "Improve support response time and resolve "
    "customer complaints quickly."
)
# Customer Risk Distribution Chart
st.subheader("Customer Risk Distribution")

risk_chart = report["risk_category"].value_counts()

st.bar_chart(risk_chart)
# Predicted Churn Distribution
st.subheader("Predicted Churn Distribution")

churn_counts = report["predicted_churn"].value_counts()

churn_counts.index = [
    "No Churn" if value == 0 else "Churn"
    for value in churn_counts.index
]

st.bar_chart(churn_counts)