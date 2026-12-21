
from ml.predict_anomaly import predict_anomaly


def test_prediction_returns_valid_result():
    sample_activity = {
        "total_events": 50,
        "failed_logins": 15,
        "sensitive_operations": 8,
        "unique_users": 10,
        "unique_event_types": 12,
        "unique_regions": 5
    }

    result = predict_anomaly(sample_activity)

    assert result["prediction"] in ["NORMAL", "ANOMALY"]
    assert isinstance(result["anomaly_score"], float)


def test_prediction_contains_required_fields():
    sample_activity = {
        "total_events": 10,
        "failed_logins": 0,
        "sensitive_operations": 0,
        "unique_users": 1,
        "unique_event_types": 2,
        "unique_regions": 1
    }

    result = predict_anomaly(sample_activity)

    assert "prediction" in result
    assert "anomaly_score" in result
