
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

    normal_activity = {
        "total_events": 5,
        "failed_logins": 0,
        "sensitive_operations": 0,
        "unique_users": 1,
        "unique_event_types": 3,
        "unique_regions": 1
    }

    suspicious_activity = {
        "total_events": 50,
        "failed_logins": 15,
        "sensitive_operations": 8,
        "unique_users": 10,
        "unique_event_types": 12,
        "unique_regions": 5
    }

    print("\nNORMAL CLOUD ACTIVITY")
    print("---------------------")
    normal_result = predict_anomaly(normal_activity)
    print("Prediction:", normal_result["prediction"])
    print("Anomaly Score:", normal_result["anomaly_score"])

    print("\nSUSPICIOUS CLOUD ACTIVITY")
    print("------------------------")
    suspicious_result = predict_anomaly(suspicious_activity)
    print("Prediction:", suspicious_result["prediction"])
    print("Anomaly Score:", suspicious_result["anomaly_score"])
