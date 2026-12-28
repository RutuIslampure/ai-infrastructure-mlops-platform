# AI Infrastructure Automation & MLOps Platform

An AI/ML infrastructure automation project demonstrating machine learning model development, API deployment, containerization, automated testing, CI/CD, application logging, prediction monitoring, and Infrastructure as Code using Python, FastAPI, Docker, GitHub Actions, Terraform, and AWS (planned).

## Project Overview

This project demonstrates how a machine learning model can be trained, deployed through a REST API, packaged into a Docker container, and validated through an automated CI pipeline.

It also implements application logging, custom prediction metrics, and Prometheus-compatible metrics to monitor model prediction activity.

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
       Prediction Monitoring
             |
        +----+----------------+
        |                     |
        v                     v
   /metrics API       /prometheus-metrics
   Custom JSON        Prometheus Format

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
| Monitoring | Custom Prediction Metrics, Prometheus Client |
| Testing | Pytest, HTTPX |
| Version Control | Git, GitHub |

## Project Structure

```text
ai-infrastructure-mlops-platform/
│
├── app/
│   ├── main.py
│   ├── metrics.py
│   └── prometheus_metrics.py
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
| GET | `/metrics` | Retrieve custom prediction metrics |
| GET | `/prometheus-metrics` | Expose application metrics in Prometheus format |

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

**Implementation note:** Custom prediction metrics are currently maintained in application memory. They reset when the application restarts and are not stored in a persistent monitoring system.

## Prometheus Metrics Exporter

The project integrates the Prometheus Python client to expose application metrics in Prometheus exposition format.

The `/prometheus-metrics` endpoint exposes:

- `ml_predictions_total`: Total number of predictions, grouped by predicted species.
- `ml_prediction_confidence`: Confidence of the latest prediction for each species.
- `ml_average_prediction_confidence`: Average prediction confidence.

The exporter also exposes default Python process and runtime metrics.

### Example Prometheus Metrics

```text
ml_predictions_total{predicted_species="setosa"} 1.0
ml_prediction_confidence{predicted_species="setosa"} 1.0
ml_average_prediction_confidence 1.0
```

**Implementation note:** The Prometheus Python client exporter is implemented and tested. A separate Prometheus server and Grafana dashboard have not yet been configured.

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/RutuIslampure/ai-infrastructure-mlops-platform.git
cd ai-infrastructure-mlops-platform
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
uvicorn app.main:app --reload
```

### 5. Access the API

Open the following URLs in your browser:

- API documentation: http://127.0.0.1:8000/docs
- Application health: http://127.0.0.1:8000/health
- Custom prediction metrics: http://127.0.0.1:8000/metrics
- Prometheus metrics: http://127.0.0.1:8000/prometheus-metrics

## Run with Docker

### Build the Docker image

```bash
docker build -t ai-mlops-platform:v4 .
```

### Run the container

```bash
docker run -d -p 8000:8000 --name ai-mlops-container ai-mlops-platform:v4
```

### View running containers

```bash
docker ps
```

### View application logs

```bash
docker logs ai-mlops-container
```

### Stop the container

```bash
docker stop ai-mlops-container
```

## Automated Testing

The project uses Pytest and FastAPI TestClient to validate application functionality.

The automated tests cover:

- Application status endpoint.
- Health check endpoint.
- Successful ML predictions.
- Invalid prediction input.
- Custom prediction metrics.
- Prediction logging and metrics updates.
- Prometheus metrics endpoint.

Run tests using:

```bash
python -m pytest -v
```

Latest local test result: **7 tests passed.**

## Continuous Integration

GitHub Actions is used to automate project validation whenever changes are pushed to the main branch or a pull request is created.

The CI pipeline includes:

1. Checking out the repository.
2. Setting up Python.
3. Installing dependencies.
4. Running automated tests.
5. Building the Docker image.
6. Formatting and validating Terraform configuration.

## Infrastructure as Code

Terraform is used to define the planned AWS infrastructure.

The current Terraform configuration includes an AWS provider and an S3 bucket resource for storing ML model artifacts.

Terraform formatting and validation have been tested locally.

**Implementation note:** AWS infrastructure is currently planned and has not been deployed.

## Future Enhancements

- Configure a dedicated Prometheus server.
- Integrate Grafana dashboards for visualization.
- Configure AWS infrastructure for application deployment.
- Automate container deployment using GitHub Actions.
- Add persistent storage for model artifacts and monitoring data.
- Extend monitoring with additional application and infrastructure metrics.

## Author

**Rutu Islampure**

GitHub: https://github.com/RutuIslampure