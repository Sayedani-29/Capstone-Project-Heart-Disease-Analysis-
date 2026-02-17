from fastapi import FastAPI
import joblib
import numpy as np
import os
from pydantic import BaseModel

# Create FastAPI app
app = FastAPI(title="Heart Disease Prediction API")

# Absolute path handling
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "model", "best_heart_disease_model.pkl")

# Load model
model = joblib.load(MODEL_PATH)

# Input schema
class PatientData(BaseModel):
    age: int
    sex: int
    chest_pain_type: int
    resting_blood_pressure: int
    cholesterol: int
    fasting_blood_sugar: int
    resting_ecg: int
    max_heart_rate: int
    exercise_induced_angina: int
    st_depression: float
    st_slope: int
    num_major_vessels: int
    thalassemia: int

@app.post("/predict")
def predict(data: PatientData):
    input_data = [[
        data.age,
        data.sex,
        data.chest_pain_type,
        data.resting_blood_pressure,
        data.cholesterol,
        data.fasting_blood_sugar,
        data.resting_ecg,
        data.max_heart_rate,
        data.exercise_induced_angina,
        data.st_depression,
        data.st_slope,
        data.num_major_vessels,
        data.thalassemia
    ]]

    prediction = model.predict(input_data)[0]

    return {
        "prediction": "Heart Disease Detected" if prediction == 1 else "No Heart Disease"
    }
