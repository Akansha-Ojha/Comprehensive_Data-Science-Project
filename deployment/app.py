import streamlit as st
import joblib
import numpy as np

model = joblib.load("deployment/model.pkl")

st.title("Customer Churn Prediction")

tenure = st.slider("Tenure", 0, 72)

monthly = st.number_input("Monthly Charges")

total = st.number_input("Total Charges")

senior = st.selectbox("Senior Citizen", ["no", "yes"])
senior = 1 if senior == "yes" else 0

contract = st.selectbox(
    "Contract Type",
    ["Month-to-month","One year","Two year"]
)

payment = st.selectbox(
    "Payment Method",
    ["Credit Card","Electronic Check","Maestro","Bank Transfer"]
)

paperless = st.selectbox(
    "Paperless Billing",
    ["No","Yes"]
)

# Convert categorical inputs to encoded values

contract_one = 1 if contract == "One year" else 0
contract_two = 1 if contract == "Two year" else 0

payment_credit = 1 if payment == "Credit Card" else 0
payment_electronic = 1 if payment == "Electronic Check" else 0

paperless_yes = 1 if paperless == "Yes" else 0


if st.button("Predict"):

    # Convert categorical to numeric (same style as training)
    contract = ["Month-to-month","One year","Two year"].index(contract)
    payment = ["Credit Card","Electronic Check","Maestro","Bank Transfer"].index(payment)
    paperless = 1 if paperless == "Yes" else 0

    # Create feature array (MATCH TRAINING ORDER)
    features = np.array([[
        tenure,
        monthly,
        total,
        senior,
        contract,
        payment,
        paperless
    ]])

    prediction = model.predict(features)

    if prediction[0] == 1:
        st.error("Customer likely to churn ❌")
    else:
        st.success("Customer likely to stay ✅")