from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import os
import pandas as pd

# defile schema request

class InsuranceRequest(BaseModel):
    age: int
    sex: str
    bmi: float
    children: int
    smoker: str
    region: str


# initialize the fastapi

app = FastAPI(title="Insurance Charges Prediction")
# load the model

model_path = os.path.join('artifacts', 'xgboost_model.pkl')
with open(model_path, mode='rb') as f:
    model = pickle.load(f)


@app.get("/")
def root():
    return {"Welcome to the Insurance charges prediction"}

@app.post("/predict")
def predict(request: InsuranceRequest):
    df = pd.DataFrame([request.model_dump()])
    prediction = model.predict(df)[0]
    return {"predicted_charges": round(float(prediction), 2)}



