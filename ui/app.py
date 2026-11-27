import os
import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://api:8000")

st.set_page_config(page_title="Iris Classifier", page_icon="🌸")
st.title("Iris Species Classifier")
st.write("Enter the four flower measurements in centimetres to predict its species.")

sepal_length = st.number_input("Sepal Length (cm)", min_value=0.0, max_value=15.0, value=5.1, step=0.1)
sepal_width = st.number_input("Sepal Width (cm)", min_value=0.0, max_value=15.0, value=3.5, step=0.1)
petal_length = st.number_input("Petal Length (cm)", min_value=0.0, max_value=15.0, value=1.4, step=0.1)
petal_width = st.number_input("Petal Width (cm)", min_value=0.0, max_value=15.0, value=0.2, step=0.1)

if st.button("Predict Species"):
    payload = {
        "feature_array": [sepal_length, sepal_width, petal_length, petal_width]
    }

    try:
        response = requests.post(f"{API_URL}/predict", json=payload, timeout=10)
        if response.status_code == 200:
            data = response.json()
            pred = data["prediction"]
            species_name = pred["class_name"].capitalize()
            class_id = pred.get("class_id ", pred.get("class_id"))
            st.success(f"Predicted Species: {species_name} (Class ID: {class_id})")
        else:
            st.error(f"API Error ({response.status_code}): {response.text}")
    except requests.exceptions.RequestException as e:
        st.error(f"Could not connect to API: {e}")