from fastapi import FastAPI
import pandas as pd
import joblib

app = FastAPI()
model = None

@app.on_event("startup")
def load_model():
    global model
    try:
        model = joblib.load("models/model.pkl")
    except:
        model = None

@app.get("/")
def home():
    return {"message": "Country Forecasting API"}

@app.get("/predict_country")
def predict_country(country: str):
    return {"country": country, "prediction": 0}

@app.get("/predict_global")
def predict_global():
    return {"global_prediction": 0}
