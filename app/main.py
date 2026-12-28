
import logging
from pathlib import Path

import joblib
from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel, Field
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST

from app.metrics import record_prediction, get_metrics
from app.prometheus_metrics import (
    PREDICTION_COUNTER,
    PREDICTION_CONFIDENCE,
    AVERAGE_CONFIDENCE,
)

# Configure application logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("mlops.predictions")

app = FastAPI(
    title="AI Infrastructure MLOps Platform",
    description="An ML model deployment automation platform",
    version="1.0.0"
)

# Load trained model
MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "model"
    / "iris_model.joblib"
)

model_data = joblib.load(MODEL_PATH)
model = model_data["model"]
class_names = model_data["class_names"]


# Input validation
class IrisInput(BaseModel):
    sepal_length: float = Field(gt=0)
    sepal_width: float = Field(gt=0)
    petal_length: float = Field(gt=0)
    petal_width: float = Field(gt=0)


@app.get("/")
def home():
    return {
        "message": "AI MLOps Platform is running",
        "status": "success"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/predict")
def predict(input_data: IrisInput):
    try:
        features = [[
            input_data.sepal_length,
            input_data.sepal_width,
            input_data.petal_length,
            input_data.petal_width
        ]]

        prediction = model.predict(features)[0]
        probabilities = model.predict_proba(features)[0]

        predicted_species = class_names[int(prediction)]
        confidence = round(float(max(probabilities)), 4)

        # Update existing custom metrics
        record_prediction(predicted_species, confidence)

        # Update Prometheus metrics
        PREDICTION_COUNTER.labels(
            predicted_species=predicted_species
        ).inc()

        PREDICTION_CONFIDENCE.labels(
            predicted_species=predicted_species
        ).set(confidence)

        current_metrics = get_metrics()
        AVERAGE_CONFIDENCE.set(
            current_metrics["average_confidence"]
        )

        # Log prediction details
        logger.info(
            "Prediction completed | Species: %s | Confidence: %.4f",
            predicted_species,
            confidence
        )

        return {
            "predicted_species": predicted_species,
            "confidence": confidence
        }

    except Exception as error:
        logger.exception("Prediction failed")

        raise HTTPException(
            status_code=500,
            detail="Prediction failed"
        ) from error


@app.get("/metrics")
def prediction_metrics():
    return get_metrics()


@app.get("/prometheus-metrics")
def prometheus_metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )
