
import pandas as pd
from pathlib import Path

from ml.predict_anomaly import load_model


def get_test_scenarios():
    """
    Test realistic cloud security activity patterns.

    These are illustrative synthetic scenarios,
    not confirmed real-world attack signatures.
    """

    scenarios = [
        {
            "scenario": "Normal Activity",
            "description": "Low-volume routine cloud activity",
            "total_events": 5,
            "failed_logins": 0,
            "sensitive_operations": 0,
            "unique_users": 1,
            "unique_event_types": 3,
            "unique_regions": 1
        },
        {
            "scenario": "Brute Force Login",
            "description": "High number of failed login attempts",
            "total_events": 20,
            "failed_logins": 12,
            "sensitive_operations": 0,
            "unique_users": 1,
            "unique_event_types": 2,
            "unique_regions": 1
        },
        {
            "scenario": "Credential Misuse",
            "description": "Several sensitive operations",
            "total_events": 12,
            "failed_logins": 1,
            "sensitive_operations": 6,
            "unique_users": 2,
            "unique_event_types": 5,
            "unique_regions": 1
        },
        {
            "scenario": "Unusual Geographic Activity",
            "description": "Activity across multiple regions",
            "total_events": 18,
            "failed_logins": 1,
            "sensitive_operations": 1,
            "unique_users": 2,
            "unique_event_types": 5,
            "unique_regions": 8
        },
        {
            "scenario": "Abnormal API Activity",
            "description": "Unusually high API event volume",
            "total_events": 45,
            "failed_logins": 2,
            "sensitive_operations": 1,
            "unique_users": 3,
            "unique_event_types": 7,
            "unique_regions": 2
        },
        {
            "scenario": "Suspicious Combined Activity",
            "description": "Moderate increases across several features",
            "total_events": 25,
            "failed_logins": 5,
            "sensitive_operations": 3,
            "unique_users": 5,
            "unique_event_types": 7,
            "unique_regions": 4
        }
    ]

    return pd.DataFrame(scenarios)


def evaluate_scenarios():

    print("Loading trained Isolation Forest model...")

    model, feature_columns = load_model()

    print("Preparing security scenarios...")

    scenarios_df = get_test_scenarios()

    X = scenarios_df[feature_columns]

    print("Running scenario predictions...")

    predictions = model.predict(X)
    scores = model.decision_function(X)

    scenarios_df["prediction"] = [
        "ANOMALY" if prediction == -1 else "NORMAL"
        for prediction in predictions
    ]

    scenarios_df["anomaly_score"] = scores.round(4)

    scenarios_df["result"] = [
        "FLAGGED" if prediction == -1 else "NOT FLAGGED"
        for prediction in predictions
    ]

    # Display results
    print("\nCLOUD SECURITY SCENARIO RESULTS")
    print("--------------------------------")

    for _, row in scenarios_df.iterrows():
        print(f"\nScenario: {row['scenario']}")
        print(f"Description: {row['description']}")
        print(f"Prediction: {row['prediction']}")
        print(f"Anomaly Score: {row['anomaly_score']}")
        print(f"Result: {row['result']}")

    # Export results
    report_directory = Path("reports")
    report_directory.mkdir(parents=True, exist_ok=True)

    output_path = report_directory / "scenario_evaluation.csv"

    scenarios_df.to_csv(output_path, index=False)

    print("\nSCENARIO REPORT GENERATED")
    print("-------------------------")
    print(f"Saved at: {output_path}")


if __name__ == "__main__":
    evaluate_scenarios()
