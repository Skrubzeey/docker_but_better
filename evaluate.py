import argparse
import json
import os
from pathlib import Path

import joblib
from dotenv import load_dotenv
from sklearn.metrics import accuracy_score, classification_report


def evaluate_model(data_path, model_path, metrics_path, min_accuracy):
    _, X_test, _, y_test = joblib.load(data_path / "prepared_data.pkl")

    model = joblib.load(model_path / "pipeline.pkl")

    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)

    print("Accuracy:", round(accuracy * 100, 3))
    print("Wyniki wytrenowanego modelu:")
    print(classification_report(y_test, y_pred))

    metrics = {
        "accuracy": float(accuracy),
        "min_accuracy": min_accuracy,
    }

    with open(metrics_path, "w") as file:
        json.dump(metrics, file, indent=4)

    if accuracy < min_accuracy:
        print("Model nie spełnia wymaganego progu jakości.")
        raise SystemExit(1)

    print("Model spełnia wymagany próg jakości.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ewaluacja jakości modelu")
    parser.add_argument(
        "--min-accuracy",
        type=float,
        default=None,
        help="Minimalna akceptowana dokładność modelu",
    )
    args = parser.parse_args()

    load_dotenv()

    DATA_PATH = Path("prepared_data")
    MODEL_DIR = Path(os.getenv("MODEL_DIR"))
    METRICS_PATH = Path("metrics.json")
    MIN_ACCURACY = args.min_accuracy
    if MIN_ACCURACY is None:
        MIN_ACCURACY = float(os.getenv("MIN_ACCURACY", "0.75"))

    evaluate_model(DATA_PATH, MODEL_DIR, METRICS_PATH, MIN_ACCURACY)
