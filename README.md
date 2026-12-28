# AI Infrastructure Automation & MLOps Platform

An AI/ML infrastructure automation project demonstrating machine learning model development, API deployment, containerization, automated testing, CI/CD, application logging, prediction monitoring, and Infrastructure as Code using Python, FastAPI, Docker, GitHub Actions, Terraform, and AWS (planned).

## Project Overview

This project demonstrates how a machine learning model can be trained, deployed through a REST API, packaged into a Docker container, and validated through an automated CI pipeline.

It also implements application logging and basic prediction metrics to track model prediction activity.

The project uses the Iris dataset and a Random Forest classifier to demonstrate the model development, deployment, and monitoring workflow.

## Architecture

```text
                 Developer
                     |
                     v
                  GitHub
                     |
                     v
             GitHub Actions CI
                     |
             +-------+-------+
             |               |
             v               v
        Python Tests     Docker Build
             |               |
             +-------+-------+
                     |
                     v
                 FastAPI App
                     |
             +-------+-------+
             |               |
             v               v
        Random Forest    Application
           Model           Logging
             |               |
             v               v
       Predictions      Docker Logs
             |
             v
       Prediction Metrics
             |
             v
         /metrics API

       Terraform Configuration
                     |
                     v
          AWS Infrastructure
               (Planned)
```

## Technologies Used

| Category | Technologies |
|---|---|
| Programming | Python |
| Machine Learning | Scikit-learn, Random Forest |
| API Development | FastAPI, Pydantic |
| Model Storage | Joblib |
| Containerization | Docker |
| CI/CD | GitHub Actions |
| Infrastructure as Code | Terraform |
| Cloud Platform | AWS (planned) |
| Logging | Python Logging |
| Monitoring | Custom Prediction Metrics |
| Testing | Pytest, HTTPX |
| Version Control | Git, GitHub |

## Project Structure

```text
ai-infrastructure-mlops-platform/
│
├── app/
│   ├── main.py
│   └── metrics.py
│
├── model/
│   ├── train.py
│   └── iris_model.joblib
│
├── tests/
│   └── test_health.py
│
├── terraform/
│   ├── main.tf
│   └── .terraform.lock.hcl
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
└── README.md
```

## Machine Learning Model

- Dataset: Iris dataset
- Algorithm: Random Forest Classifier
- Number of estimators: 100
- Train-test split: 80:20
- Random state: 42
- Test accuracy: 90%

The trained model is saved using Joblib and loaded by the FastAPI application for predictions.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application status |
| GET | `/health` | Application health check |
| POST | `/predict` | Predict Iris flower species |
| GET | `/metrics` | Retrieve prediction metrics |

### Sample Prediction Request

```json
{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}
```

### Sample Prediction Response

```json
{
  "predicted_species": "setosa",
  "confidence": 1.0
}
```

## Application Logging

Python's built-in logging module is used to record prediction events.

The application logs:
- Successful prediction events.
- Predicted species.
- Prediction confidence.
- Prediction errors.

When running inside Docker, application logs can be viewed using:

```bash
docker logs ai-mlops-container
```

Example log:

```text
INFO - Prediction completed | Species: setosa | Confidence: 1.0000
```

## Prediction Monitoring

A custom metrics module (`app/metrics.py`) tracks prediction activity.

The `/metrics` endpoint provides:

- Total number of predictions.
- Number of predictions for each Iris species.
- Average prediction confidence.

### Sample Metrics Response

```json
{
  "total_predictions": 1,
  "predictions_by_species": {
    "setosa": 1,
    "versicolor": 0,
    "virginica": 0
  },
  "average_confidence": 1.0
}
```

**Implementation note:** Metrics are currently maintained in application memory. They reset when the application restarts and are not yet stored in a persistent monitoring system.

## Run Locally

### 1. Clone the repository

```bash
git clone https://