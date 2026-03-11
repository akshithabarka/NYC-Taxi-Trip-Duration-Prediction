import streamlit as st
import numpy as np

st.title("Taxi Trip Duration Prediction")

distance = st.number_input("Distance (km)")
passengers = st.number_input("Passenger Count")

if st.button("Predict"):

    prediction = distance * 120 + passengers * 10

    st.success(f"Estimated Trip Duration: {prediction} seconds")