
import streamlit as st
import pandas as pd
import joblib

# Load trained model and scaler
model = joblib.load("models/best_model.pkl")
scaler = joblib.load("models/scaler.pkl")

st.title("Cafe Sales Prediction")
st.write("Predict the total spending of a cafe transaction.")

# Categorical inputs
item = st.selectbox(
    "Select Item",
    ["Coffee", "Cake", "Cookie", "Salad",
     "Smoothie", "Sandwich", "Juice", "Tea"]
)

location = st.selectbox(
    "Select Location",
    ["Takeaway", "In-store"]
)

payment_method = st.selectbox(
    "Select Payment Method",
    ["Cash", "Credit Card", "Digital Wallet"]
)

# Numerical inputs
quantity = st.number_input("Quantity", min_value=1, value=1)
price = st.number_input("Price Per Unit", min_value=0.0, value=5.0)
year = st.number_input("Year", min_value=2000, max_value=2100, value=2026)
month = st.selectbox("Month", list(range(1, 13)))
days = st.selectbox("Day", list(range(1, 32)))

# Label encoding mappings
item_mapping = {
    "Cake": 0,
    "Coffee": 1,
    "Cookie": 2,
    "Juice": 3,
    "Salad": 4,
    "Sandwich": 5,
    "Smoothie": 6,
    "Tea": 7
}

location_mapping = {
    "In-store": 0,
    "Takeaway": 1
}

# Prediction button
if st.button("Predict Total Spending"):

    # Prepare input features
    input_data = pd.DataFrame([{
        "Item": item_mapping[item],
        "Quantity": quantity,
        "Price Per Unit": price,
        "Location": location_mapping[location],
        "Year": year,
        "Month": month,
        "Days": days,
        "Payment Method_Cash": 1 if payment_method == "Cash" else 0,
        "Payment Method_Credit Card": 1 if payment_method == "Credit Card" else 0,
        "Payment Method_Digital Wallet": 1 if payment_method == "Digital Wallet" else 0
    }])

    # Apply the previously fitted scaler
    scaled_input = scaler.transform(input_data)

    # Predict
    prediction = model.predict(scaled_input)

    st.success(f"Predicted Total Spending: {prediction[0]:.2f}")
