from fastapi import FastAPI, HTTPException
import joblib
import pandas as pd
from pydantic import BaseModel, Field

app = FastAPI()

class HouseFeatures(BaseModel):
    MedInc: float = Field(gt=0, description="Median income in block group")
    HouseAge: float = Field(gt=0)
    AveRooms: float = Field(gt=0)
    AveBedrms: float = Field(gt=0)
    Population: float = Field(gt=0)
    AveOccup: float = Field(gt=0)   
    Latitude: float = Field(gt=-90, lt=90)
    Longitude: float = Field(gt=-180, lt=180)

@app.get("/")
def home():
    return {
        "message": "Welcome to the House Price Prediction API!",
        "status":"running the model",
        "endpoint": "send post request to /predict"
        }

@app.post("/predict")
def predict_price(features: HouseFeatures):
    try:
        # Load the trained model and feature columns
        model = joblib.load('house_price_predictor.joblib')
        feature_columns = joblib.load('feature_columns.joblib')

        # Convert input features to DataFrame
        input_data = pd.DataFrame([features.dict()])

        # Ensure the input data has the same columns as the training data
        if not all(col in input_data.columns for col in feature_columns):
            raise HTTPException(status_code=400, detail="Input features do not match the expected format.")

        # Predict house price
        prediction = model.predict(input_data[feature_columns])
        return {"predicted_price": prediction[0]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))