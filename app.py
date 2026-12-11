import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(page_title="Pakistan Monsoon Rainfall Predictor", page_icon="🌧️", layout="centered")

ARTIFACT_PATH = Path(__file__).parent / "rainfall_models.joblib"

st.title("Pakistan Monsoon Rainfall Predictor")
st.caption("Enter the monthly climate conditions to get predictions from the two trained models.")

if not ARTIFACT_PATH.exists():
    st.error("Model file not found. First run the notebook's final 'Export models' cell to create rainfall_models.joblib, then place it beside app.py.")
    st.stop()

artifacts = joblib.load(ARTIFACT_PATH)
regression_model = artifacts["regression_model"]       # Random Forest Regressor
classification_model = artifacts["classification_model"]  # Logistic Regression
feature_columns = artifacts["feature_columns"]

st.subheader("Monthly input")

with st.form("prediction_form"):
    col1, col2 = st.columns(2)
    with col1:
        year = st.number_input("Year", min_value=1901, max_value=2100, value=2026, step=1)
        month = st.selectbox(
            "Month",
            options=list(range(1, 13)),
            format_func=lambda m: pd.Timestamp(2000, m, 1).strftime("%B"),
            index=6
        )
        temperature = st.number_input("Temperature (°C)", min_value=-20.0, max_value=60.0, value=30.0, step=0.1)
    with col2:
        lag_1 = st.number_input("Rainfall previous month (mm)", min_value=0.0, value=20.0, step=1.0)
        lag_3 = st.number_input("Rainfall 3 months ago (mm)", min_value=0.0, value=20.0, step=1.0)
        lag_12 = st.number_input("Rainfall same month last year (mm)", min_value=0.0, value=20.0, step=1.0)
        rolling_3 = st.number_input("Average rainfall of previous 3 months (mm)", min_value=0.0, value=20.0, step=1.0)

    submitted = st.form_submit_button("Predict rainfall", type="primary", use_container_width=True)

if submitted:
    month_number = int(month)
    input_row = pd.DataFrame([{
        "Year": int(year),
        "Month_Number": month_number,
        "Temperature_C": float(temperature),
        "Is_Monsoon": int(month_number in [7, 8, 9]),
        "Rainfall_Lag_1": float(lag_1),
        "Rainfall_Lag_3": float(lag_3),
        "Rainfall_Lag_12": float(lag_12),
        "Rainfall_Rolling_3": float(rolling_3),
    }])[feature_columns]

    predicted_rainfall = max(0.0, float(regression_model.predict(input_row)[0]))
    high_rainfall_class = int(classification_model.predict(input_row)[0])
    high_rainfall_probability = float(classification_model.predict_proba(input_row)[0][1])

    st.divider()
    st.subheader("Prediction results")
    a, b = st.columns(2)
    with a:
        st.metric("Predicted monthly rainfall", f"{predicted_rainfall:.2f} mm")
        st.caption("Random Forest Regression")
    with b:
        st.metric("Rainfall category", "High rainfall" if high_rainfall_class == 1 else "Normal rainfall")
        st.caption("Logistic Regression")

    st.write(f"**Model-estimated probability of high rainfall:** {high_rainfall_probability:.1%}")
    st.progress(min(max(high_rainfall_probability, 0.0), 1.0))
    st.info("It is a model estimate, not an official flood warning.")

st.divider()
st.caption("Note: The models were trained on historical monthly data. Temperature for the target month must be known or forecast separately. Predictions are experimental and should not be used alone for safety or emergency decisions.")
