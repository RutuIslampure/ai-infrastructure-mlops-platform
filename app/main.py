from fastapi import FastAPI

app = FastAPI(
    title="AI Infrastructure MLOps Platform",
    description="An ML model deployment automation platform",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "AI MLOps Platform is running",
        "status": "success"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}
