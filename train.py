import argparse
import os
from pathlib import Path

import joblib
from dotenv import load_dotenv
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def train_pipeline(path, output_path, epochs=10):
    X_train, _, y_train, _ = joblib.load(path / "prepared_data.pkl")

    pipeline = Pipeline(
        [
            ("scaler", StandardScaler()),
            ("classifier", LogisticRegression(max_iter=epochs)),
        ]
    )
    pipeline.fit(X_train, y_train)
    joblib.dump(pipeline, os.path.join(output_path, "pipeline.pkl"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Trenowanie modelu klasyfikacyjnego")
    parser.add_argument(
        "--epochs",
        type=int,
        default=10,
        help="Maksymalna liczba iteracji optymalizatora",
    )
    args = parser.parse_args()

    load_dotenv()
    DATA_PATH = Path(os.getenv("DATA_PATH"))
    MODEL_DIR = Path(os.getenv("MODEL_DIR"))

    train_pipeline(DATA_PATH, MODEL_DIR, epochs=args.epochs)
