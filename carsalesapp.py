import streamlit as st
import numpy as np
import pandas as pd
import pickle

# Load trained model
model = pickle.load(open('lr_model.pkl', 'rb'))

# Streamlit UI Setup
st.set_page_config(
    page_title="Used Car Price Predictor",
    layout="centered"
)

# ---- Center Container ----
with st.container():
    st.title("🚗 Used Car Price Prediction")
    st.write("Enter the details below to predict the car’s resale price.")

    st.markdown("### Car Details")

    kms = st.number_input("Kilometers Driven", min_value=0, max_value=300000, step=1000)
    age = st.number_input("Age of the Car (years)", min_value=0, max_value=25, step=1)
    oprice = st.number_input("Original Price (Rs.)", min_value=500000, max_value=5000000, step=10000)

    fuel_type = st.selectbox("Fuel Type", ["CNG", "Diesel", "Petrol", "Other"])
    transmission = st.radio("Transmission", ["Manual", "Automatic"], horizontal=True)

# ---- Encoding ----
if fuel_type == "Petrol":
    fuel = [0.0, 0.0, 1.0]
elif fuel_type == "Diesel":
    fuel = [0.0, 1.0, 0.0]
elif fuel_type == "CNG":
    fuel = [1.0, 0.0, 0.0]
else:
    fuel = [0.0, 0.0, 0.0]

if transmission == "Automatic":
    transmission_vals = [1.0, 0.0]
else:
    transmission_vals = [0.0, 1.0]

# ---- Input Validation ----
validation_errors = []

if kms == 0:
    validation_errors.append("• Kilometers driven cannot be 0 for a used car.")

if age == 0:
    validation_errors.append("• Car age cannot be 0 unless it is brand new.")

if oprice < 500000:
    validation_errors.append("• Original price seems too low (must be at least 500,000).")

# ---- Prediction ----
if st.button("🔮 Predict Price"):

    if validation_errors:
        st.error("Please fix the following issues:\n" + "\n".join(validation_errors))

    else:
        # Create DataFrame with feature names
        columns = [
            "oprice", "kms", "age",
            "fuel_CNG", "fuel_Diesel", "fuel_Petrol",
            "trans_Automatic", "trans_Manual"
        ]

        df = pd.DataFrame([[
            oprice, kms, age,
            fuel[0], fuel[1], fuel[2],
            transmission_vals[0], transmission_vals[1]
        ]], columns=columns)

        # Predict without warnings
        result = np.round(model.predict(df))

        st.success(f"Predicted Car Price: ₹ {result[0]:,.0f}")
