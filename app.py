import streamlit as st
import requests

st.title("💡 Insurance Charges Predictor")

# User inputs
age = st.number_input("Age", min_value=0, max_value=100, value=25)
sex = st.selectbox("Sex", ["male", "female"])
bmi = st.number_input("BMI", min_value=10.0, max_value=50.0, value=25.0)
children = st.number_input("Children", min_value=0, max_value=10, value=0)
smoker = st.selectbox("Smoker", ["yes", "no"])
region = st.selectbox("Region", ["southeast", "southwest", "northeast", "northwest"])

if st.button("Predict Charges"):
    # Call FastAPI
    url = "http://127.0.0.1:8080/predict"
    payload = {
        "age": age,
        "sex": sex,
        "bmi": bmi,
        "children": children,
        "smoker": smoker,
        "region": region
    }
    response = requests.post(url, json=payload)

    if response.status_code == 200:
        result = response.json()
        st.success(f"💰 Predicted Charges: ${result['predicted_charges']}")
    else:
        st.error("Error in prediction API.")
