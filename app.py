
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import joblib
import numpy as np
import os

# Create FastAPI app
app = FastAPI(title="House Price Prediction API")

# Project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Static files path
STATIC_DIR = os.path.join(BASE_DIR, "static")

# Templates path
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")

# Model path
MODEL_PATH = os.path.join(BASE_DIR, "model", "house_model.pkl")

# Load machine learning model
model = joblib.load(MODEL_PATH)

# Mount CSS and JavaScript files
app.mount(
    "/static",
    StaticFiles(directory=STATIC_DIR),
    name="static"
)

# HTML templates
templates = Jinja2Templates(directory=TEMPLATES_DIR)


# Input data structure
class HouseFeatures(BaseModel):
    area: float
    bedrooms: int
    bathrooms: int
    age: int
    location_score: float


# Home page
@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"request": request}
    )


# Prediction API
@app.post("/predict")
async def predict_price(features: HouseFeatures):

    input_data = np.array([[
        features.area,
        features.bedrooms,
        features.bathrooms,
        features.age,
        features.location_score
    ]])

    prediction = model.predict(input_data)[0]

    return {
        "predicted_price": round(float(prediction), 2),
        "currency": "USD"
    }


# Health check
@app.get("/health")
async def health_check():

    return {"status": "ok"}


# Run application
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        reload=False
    )
