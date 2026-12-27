
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from pathlib import Path
import joblib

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

        return {
            "predicted_species": class_names[int(prediction)],
            "confidence": round(float(max(probabilities)), 4)
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Prediction failed"
        ) from error
