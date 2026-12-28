
import logging

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "success"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_prediction_endpoint():
    response = client.post(
        "/predict",
        json={
            "sepal_length": 5.1,
            "sepal_width": 3.5,
            "petal_length": 1.4,
            "petal_width": 0.2
        }
    )

    assert response.status_code == 200

    result = response.json()

    assert result["predicted_species"] == "setosa"
    assert 0 <= result["confidence"] <= 1


def test_prediction_invalid_input():
    response = client.post(
        "/predict",
        json={
            "sepal_length": -5.1,
            "sepal_width": 3.5,
            "petal_length": 1.4,
            "petal_width": 0.2
        }
    )

    assert response.status_code == 422


def test_metrics_endpoint():
    response = client.get("/metrics")

    assert response.status_code == 200

    result = response.json()

    assert "total_predictions" in result
    assert "predictions_by_species" in result
    assert "average_confidence" in result


def test_prediction_updates_metrics_and_logs(caplog):
    caplog.set_level(logging.INFO, logger="mlops.predictions")

    before = client.get("/metrics").json()

    response = client.post(
        "/predict",
        json={
            "sepal_length": 5.1,
            "sepal_width": 3.5,
            "petal_length": 1.4,
            "petal_width": 0.2
        }
    )

    assert response.status_code == 200

    result = response.json()
    predicted_species = result["predicted_species"]

    after = client.get("/metrics").json()

    assert after["total_predictions"] == before["total_predictions"] + 1

    assert (
        after["predictions_by_species"][predicted_species]
        == before["predictions_by_species"][predicted_species] + 1
    )

    assert 0 <= after["average_confidence"] <= 1

    assert "Prediction completed" in caplog.text
    assert predicted_species in caplog.text


def test_prometheus_metrics_endpoint():
    response = client.get("/prometheus-metrics")

    assert response.status_code == 200
    assert "text/plain" in response.headers["content-type"]

    assert "ml_predictions_total" in response.text
    assert "ml_prediction_confidence" in response.text
    assert "ml_average_prediction_confidence" in response.text
