# AI Infrastructure Automation & MLOps Platform

An end-to-end AI/ML infrastructure automation project demonstrating machine learning model development, API deployment, containerization, automated testing, CI/CD, and Infrastructure as Code using Python, FastAPI, Docker, GitHub Actions, Terraform, and AWS.

## Project Overview

This project demonstrates how a machine learning model can be trained, deployed through a REST API, packaged into a Docker container, and validated through an automated CI pipeline.

The project uses the Iris dataset and a Random Forest classifier to demonstrate the complete model development and serving workflow.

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
     Python Tests    Docker Build
          |               |
          +-------+-------+
                  |
                  v
             FastAPI App
                  |
                  v
          Random Forest Model
                  |
                  v
          Prediction Response

       Terraform Configuration
                  |
                  v
       AWS Infrastructure (planned)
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
| Testing | Pytest, HTTPX |
| Version Control | Git, GitHub |

## Project Structure

```text
ai-infrastructure-mlops-platform/
│
├── app/
│   └── main.py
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
| GET | `/health` | Health check |
| POST | `/predict` | Predict Iris flower species |

### Sample Prediction Request

```json
{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}
```

### Sample Response

```json
{
  "predicted_species": "setosa",
  "confidence": 1.0
}
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/RutuIslampure/ai-infrastructure-mlops-platform.git
cd ai-infrastructure-mlops-platform
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m uvicorn app.main:app --reload
```

Open the interactive API documentation:

http://127.0.0.1:8000/docs

## Run with Docker

### Build the Docker image

```bash
docker build -t ai-mlops-platform:v2 .
```

### Start the container

```bash
docker run -d -p 8000:8000 --name ai-mlops-container ai-mlops-platform:v2
```

Access the API documentation:

http://127.0.0.1:8000/docs

### Stop the container

```bash
docker stop ai-mlops-container
docker rm ai-mlops-container
```

## Automated Testing

Run the test suite:

```bash
python -m pytest -v
```

The current test suite covers:

- Application home endpoint
- Health check endpoint
- ML prediction endpoint
- Invalid prediction input validation

**Current result: 4 tests passed.**

## CI/CD Pipeline

GitHub Actions automatically runs the following checks when code is pushed to the `main` branch or a pull request targets it:

1. Checks out the repository.
2. Sets up Python.
3. Installs project dependencies.
4. Runs automated tests.
5. Builds the Docker image.
6. Validates Terraform formatting.
7. Initializes Terraform without a backend.
8. Validates Terraform configuration.

Both CI jobs have passed in the latest workflow run.

## Infrastructure as Code

Terraform is used to define the planned AWS infrastructure.

The current configuration includes an AWS S3 bucket resource for storing ML artifacts. Terraform formatting and validation have been tested locally and in GitHub Actions.

**Note:** AWS infrastructure has not yet been deployed.

## Future Enhancements

- AWS ECR integration for Docker image storage.
- AWS ECS Fargate for container deployment.
- GitHub Actions deployment automation using secure OIDC authentication.
- Amazon CloudWatch monitoring and logging.
- Amazon S3 integration for model artifact storage.
- Model versioning and automated retraining.
- Enhanced application monitoring and observability.

## Project Status

**Current stage:** Local ML model deployment, Docker containerization, automated testing, CI/CD, and Terraform validation completed.

AWS deployment and cloud monitoring are planned future enhancements.

## Author

**Rutu Islampure**

GitHub: https://github.com/RutuIslampure