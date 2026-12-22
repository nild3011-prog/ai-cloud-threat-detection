
import numpy as np
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

from ml.train_model import (
    generate_training_data,
    FEATURE_COLUMNS
)

from ml.predict_anomaly import load_model


def generate_test_data(samples=1000, random_state=100):
    """
    Generate labelled synthetic test data.

    Label:
    0 = Normal activity
    1 = Anomalous activity
    """

    rng = np.random.default_rng(random_state)

    normal_data = generate_training_data(
        samples=samples,
        random_state=random_state
    )

    anomaly_data = []

    for _ in range(samples):
        anomaly_data.append([
            rng.integers(40, 100),  # total events
            rng.integers(10, 30),   # failed logins
            rng.integers(5, 20),    # sensitive operations
            rng.integers(5, 15),    # unique users
            rng.integers(8, 20),    # event types
            rng.integers(4, 10)     # regions
        ])

    anomaly_data = np.array(anomaly_data)

    X = np.vstack([normal_data, anomaly_data])

    y = np.concatenate([
        np.zeros(samples),
        np.ones(samples)
    ])

    return X, y


def evaluate_model():

    print("Loading trained model...")

    model, feature_columns = load_model()

    print("Generating test dataset...")

    X, y_true = generate_test_data()

    test_df = pd.DataFrame(
        X,
        columns=feature_columns
    )

    print("Evaluating model...")

    predictions = model.predict(test_df)

    # Convert Isolation Forest output:
    # -1 = anomaly, 1 = normal
    y_pred = np.where(predictions == -1, 1, 0)

    accuracy = accuracy_score(y_true, y_pred)
    precision = precision_score(
        y_true, y_pred, zero_division=0
    )
    recall = recall_score(
        y_true, y_pred, zero_division=0
    )
    f1 = f1_score(
        y_true, y_pred, zero_division=0
    )

    matrix = confusion_matrix(y_true, y_pred)

    tn, fp, fn, tp = matrix.ravel()

    false_positive_rate = (
        fp / (fp + tn) if (fp + tn) > 0 else 0
    )

    print("\nMODEL EVALUATION RESULTS")
    print("------------------------")

    print(f"Accuracy: {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1 Score: {f1:.4f}")
    print(f"False Positive Rate: {false_positive_rate:.4f}")

    print("\nCONFUSION MATRIX")
    print("----------------")
    print(matrix)

    print("\nCLASSIFICATION REPORT")
    print("---------------------")

    print(
        classification_report(
            y_true,
            y_pred,
            target_names=["Normal", "Anomaly"],
            zero_division=0
        )
    )


if __name__ == "__main__":
    evaluate_model()
