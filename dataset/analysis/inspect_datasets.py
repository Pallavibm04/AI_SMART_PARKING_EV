
import pandas as pd
from pathlib import Path

# Project dataset paths
PROJECT_DIR = Path(__file__).resolve().parents[2]

PARKING_FILE = PROJECT_DIR / "dataset" / "parking" / "parking_finall.csv"
EV_FILE = PROJECT_DIR / "dataset" / "real_world" / "india_ev_charging_station1.csv"


def inspect_dataset(file_path, dataset_name):

    print("\n" + "=" * 70)
    print(f"DATASET INSPECTION: {dataset_name}")
    print("=" * 70)

    if not file_path.exists():
        print(f"ERROR: File not found: {file_path}")
        return

    df = pd.read_csv(file_path, low_memory=False)

    print("\n1. Dataset Shape")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\n2. Column Names")
    for column in df.columns:
        print(f"- {column}")

    print("\n3. Data Types")
    print(df.dtypes)

    print("\n4. Missing Values")
    missing = df.isnull().sum()
    print(missing[missing > 0] if missing.any() else "No missing values")

    print("\n5. Duplicate Records")
    print(df.duplicated().sum())

    print("\n6. First Five Records")
    print(df.head().to_string(index=False))

    print("\n7. Memory Usage")
    print(f"{df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")


if __name__ == "__main__":

    inspect_dataset(PARKING_FILE, "PARKING DATASET")

    inspect_dataset(EV_FILE, "EV CHARGING DATASET")
