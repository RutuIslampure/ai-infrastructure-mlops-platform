
from prometheus_client import Counter, Gauge

# Count the total number of ML predictions
PREDICTION_COUNTER = Counter(
    "ml_predictions_total",
    "Total number of ML predictions",
    ["predicted_species"]
)

# Track the confidence of the latest prediction
PREDICTION_CONFIDENCE = Gauge(
    "ml_prediction_confidence",
    "Confidence score of the latest ML prediction",
    ["predicted_species"]
)

# Track the average confidence across predictions
AVERAGE_CONFIDENCE = Gauge(
    "ml_average_prediction_confidence",
    "Average confidence of ML predictions"
)
