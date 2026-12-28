
# Store prediction metrics in memory

prediction_count = 0

species_counts = {
    "setosa": 0,
    "versicolor": 0,
    "virginica": 0
}

total_confidence = 0.0


def record_prediction(species: str, confidence: float):
    global prediction_count, total_confidence

    prediction_count += 1
    species_counts[species] += 1
    total_confidence += confidence


def get_metrics():
    average_confidence = (
        total_confidence / prediction_count
        if prediction_count > 0
        else 0.0
    )

    return {
        "total_predictions": prediction_count,
        "predictions_by_species": species_counts.copy(),
        "average_confidence": round(average_confidence, 4)
    }
