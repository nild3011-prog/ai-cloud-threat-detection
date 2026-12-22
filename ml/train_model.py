
import pandas as pd
import pickle
from pathlib import Path
import numpy as np
from sklearn.ensemble import IsolationForest


FEATURE_COLUMNS = [
    "total_events",
    "failed_logins",
    "sensitive_operations",
    "unique_users",
    "unique_event_types",
    "unique_regions"
]


def generate_training_data(samples=3000, random_state=42):
    """
    Generate synthetic baseline data representing
    different levels of normal cloud activity.
    """

    rng = np.random.default_rng(random_state)

    data = []

    for _ in range(samples):

        # Generate different normal activity levels
        activity_level = rng.choice(
            ["low", "medium", "high"],
            p=[0.70, 0.25, 0.05]
        )

        if activity_level == "low":
            total_events = rng.poisson(3) + 1
        elif activity_level == "medium":
            total_events = rng.poisson(15) + 1
        else:
            total_events = rng.poisson(40) + 1

        # Generate realistic feature relationships
        failed_logins = rng.binomial(
            total_events, 0.02
        )

        sensitive_operations = rng.binomial(
            total_events, 0.01
        )

        unique_users = rng.integers(
            1, min(total_events, 5) + 1
        )

        unique_event_types = rng.integers(
            1, min(total_events, 7) + 1
        )

        unique_regions = rng.integers(
            1, min(total_events, 4) + 1
        )

        data.append([
            total_events,
            failed_logins,
            sensitive_operations,
            unique_users,
            unique_event_types,
            unique_regions
        ])

    return np.array(data)


def train_model():

    training_data = generate_training_data()

    training_df = pd.DataFrame(
        training_data,
        columns=FEATURE_COLUMNS
    )

    model = IsolationForest(
        n_estimators=200,
        contamination=0.03,
        random_state=42
    )

    model.fit(training_df)

    model_directory = Path("ml/saved_models")
    model_directory.mkdir(parents=True, exist_ok=True)

    model_path = model_directory / "isolation_forest.pkl"

    with model_path.open("wb") as file:
        pickle.dump(
            {
                "model": model,
                "feature_columns": FEATURE_COLUMNS
            },
            file
        )

    print("Machine Learning model trained successfully!")
    print(f"Training samples: {len(training_data)}")
    print(f"Model saved at: {model_path}")


if __name__ == "__main__":
    train_model()
