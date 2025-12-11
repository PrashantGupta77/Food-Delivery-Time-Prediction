import streamlit as st
import joblib
import pandas as pd
import numpy as np

# Load model & feature list
model = joblib.load("model.pkl")
features = joblib.load("features.pkl")

st.title("🚚 Delivery Time Prediction App")

st.write("Enter the order details to predict estimated delivery time.")


# -----------------------
# USER INPUTS
# -----------------------

distance = st.number_input("Distance (km)", min_value=0.0, max_value=100.0, value=5.0)
prep_time = st.number_input("Preparation Time (minutes)", min_value=0, max_value=120, value=10)

weather = st.selectbox("Weather", ["Clear", "Foggy", "Rainy", "Snowy", "Windy"])
traffic = st.selectbox("Traffic Level", ["Low", "Medium", "High"])
time_of_day = st.selectbox("Time of Day", ["Morning", "Afternoon", "Evening", "Night"])
vehicle = st.selectbox("Vehicle Type", ["Bike", "Car", "Scooter"])


# -----------------------
# CREATE INPUT DATAFRAME
# -----------------------

input_data = {
    "Distance_km": distance,
    "Preparation_Time_min": prep_time,
    f"Weather_{weather}": 1,
    f"Traffic_Level_{traffic}": 1,
    f"Time_of_Day_{time_of_day}": 1,
    f"Vehicle_Type_{vehicle}": 1
}

# Create empty dataframe with all feature columns
df_input = pd.DataFrame(columns=features)

# Fill with zeros
df_input.loc[0] = 0

# Update selected values
for key, value in input_data.items():
    if key in df_input.columns:
        df_input.loc[0, key] = value


# -----------------------
# PREDICT BUTTON
# -----------------------

if st.button("Predict Delivery Time"):
    prediction = model.predict(df_input)[0]
    st.success(f"Estimated Delivery Time: **{round(prediction, 2)} minutes**")
