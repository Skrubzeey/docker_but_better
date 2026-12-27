import os
from pathlib import Path

import joblib
from dotenv import load_dotenv

from data_prep import load_data, split_data


def prepare_data(data_path, output_path, test_size, seed):
    data = load_data(data_path)

    X_train, X_test, y_train, y_test = split_data(data, test_size, seed)

    output_path.mkdir(parents=True, exist_ok=True)

    joblib.dump(
        (X_train, X_test, y_train, y_test),
        output_path / "prepared_data.pkl",
    )


if __name__ == "__main__":
    load_dotenv(".env.train")

    DATA_PATH = Path(os.getenv("DATA_PATH"))
    TEST_SIZE = float(os.getenv("TEST_SIZE"))
    RANDOM_SEED = int(os.getenv("RANDOM_SEED"))
    OUTPUT_PATH = Path("prepared_data")

    prepare_data(DATA_PATH, OUTPUT_PATH, TEST_SIZE, RANDOM_SEED)
