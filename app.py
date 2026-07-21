import streamlit as st
import numpy as np
import joblib


model = joblib.load("plant_model.pkl")
scaler = joblib.load("scaler.pkl")


st.title("🌱 Plant Disease Prediction")

st.write("Enter plant details to predict disease")


temperature = st.number_input("Temperature")
humidity = st.number_input("Humidity")
rainfall = st.number_input("Rainfall")
soil_ph = st.number_input("Soil pH")


if st.button("Predict"):

    data = np.array([[temperature, humidity, rainfall, soil_ph]])

    data = scaler.transform(data)

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error("Plant Disease Detected")
    else:
        st.success("Plant is Healthy")