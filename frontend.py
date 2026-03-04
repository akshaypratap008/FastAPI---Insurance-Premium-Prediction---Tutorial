import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/predict"

st.set_page_config(page_title="Insurance Premium Predictor", layout="centered")

st.title("Insurance Premium Category Predictor")

# --- Input Form ---
with st.form("prediction_form"):
    st.subheader("Enter your Details")

    age = st.number_input("Age", min_value=1, max_value=119, value=30)
    weight = st.number_input("Weight (kg)", min_value=1.0, value=65.0)
    height = st.number_input("Height (m)", min_value=0.5, max_value=2.5, value = 1.7)
    income_lpa = st.number_input('Annual Income', min_value=0.1, max_value=10.0, value = 10.0)
    smoker = st.selectbox("Smoker", options=[True, False])
    city = st.text_input("City", value = 'Mumbai')
    occupation = st.selectbox("Occupation", ["retired", "freelancer", "student", "government_job", "business_owner", 'unemployed', 'private_job'])

    submit = st.form_submit_button("Predict")

    if submit:
        input_data = {
            'age': age,
            'weight': weight,
            'height': height,
            'income_lpa': income_lpa,
            'smoker': smoker,
            'city': city,
            'occupation': occupation
        }

        try:
            response = requests.post(url=API_URL, json=input_data)
            if response.status_code == 200:
                result = response.json()
                st.success(f'Predicted Insurance premium category is **{result}**')
            else:
                st.error(f"API error: {response.status_code} - {response.text}")
        except requests.exceptions.ConnectionError:
            st.error("Couldn't connect to FastAPI server.")
