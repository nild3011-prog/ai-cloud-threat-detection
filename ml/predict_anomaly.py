
import pickle
import pandas as pd
from pathlib import Path

MODEL_PATH = Path(__file__).parent / "saved_models" / "isolation_forest.pkl"


def load_model():
    with open(MODEL_PATH, "rb") as file:
        saved_data = pickle.load(file)

    return saved_data["model"], saved_data["feature_columns"]


def predict_anomaly(features):
    model, feature_columns = load_model()

    input_data = pd.DataFrame(
        [features],
        columns=feature_columns
    )

    prediction = model.predict(input_data)[0]
    anomaly_score = model.decision_function(input_data)[0]

    return {
        "prediction": "ANOMALY" if prediction == -1 else "NORMAL",
        "anomaly_score": round(float(anomaly_score), 4)
    }


if __name__ == "__main__":
    sample_activity = {
        "total_events": 50,
        "failed_logins": 15,
        "sensitive_operations": 8,
        "unique_users": 10,
        "unique_event_types": 12,
        "unique_regions": 5
    }

    result = predict_anomaly(sample_activity)

    print("Cloud Security Analysis")
    print("-----------------------")
    print("Prediction:", result["prediction"])
    print("Anomaly Score:", result["anomaly_score"])
