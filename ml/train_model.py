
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


def generate_training_data(samples=1000, random_state=42):
    """
    Generate synthetic baseline data representing
    ordinary cloud activity.

    This is for initial development, not real
    production training data.
    """

    rng = np.random.default_rng(random_state)

    data = np.column_stack([
        rng.poisson(10, samples),   # Total events
        rng.poisson(0.2, samples),  # Failed logins
        rng.poisson(0.5, samples),  # Sensitive operations
        rng.integers(1, 4, samples), # Unique users
        rng.integers(1, 6, samples), # Event types
        rng.integers(1, 3, samples)  # Regions
    ])

    return data


def train_model():

    training_data = generate_training_data()

    model = IsolationForest(
        n_estimators=200,
        contamination="auto",
        random_state=42
    )

    model.fit(training_data)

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
