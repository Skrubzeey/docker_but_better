from pathlib import Path
import os

import joblib
from dotenv import load_dotenv
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def train_pipeline(path, output_path):
    X_train, _, y_train, _ = joblib.load(
        path / "prepared_data.pkl"
    )

    pipeline = Pipeline(
        [("scaler", StandardScaler()),
         ("classifier", LogisticRegression())]
    )
    pipeline.fit(X_train, y_train)
    joblib.dump(pipeline, os.path.join(output_path, "pipeline.pkl"))


# urchomienie skryptu
load_dotenv()
DATA_PATH = Path(os.getenv("DATA_PATH"))
MODEL_DIR = Path(os.getenv("MODEL_DIR"))

train_pipeline(DATA_PATH, MODEL_DIR)
