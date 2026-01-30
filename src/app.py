from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import numpy as np
import os

# Initialize App
app = FastAPI(title="Housing Price Prediction API")

# Load Model
# We load it once when the app starts so we don't reload it for every request
model_path = os.path.join(os.path.dirname(__file__), '../model/housing_model.pkl')
model = joblib.load(model_path)

# Define the Input Schema (Data Validation)
# These match the features in the California dataset
class HousingFeatures(BaseModel):
    MedInc: float
    HouseAge: float
    AveRooms: float
    AveBedrms: float
    Population: float
    AveOccup: float
    Latitude: float
    Longitude: float

@app.get("/")
def home():
    return {"message": "Housing Price API is running. Send POST request to /predict"}

@app.post("/predict")
def predict_price(features: HousingFeatures):
    try:
        # Convert input data to array for the model
        data = np.array([[
            features.MedInc, features.HouseAge, features.AveRooms,
            features.AveBedrms, features.Population, features.AveOccup,
            features.Latitude, features.Longitude
        ]])
        
        # Make Prediction
        prediction = model.predict(data)
        
        # Return result (The target is in $100,000s)
        return {
            "predicted_price_index": prediction[0],
            "estimated_value_usd": prediction[0] * 100000
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))