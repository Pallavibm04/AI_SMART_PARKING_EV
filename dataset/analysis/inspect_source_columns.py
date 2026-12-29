from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "preprocessing"
    / "india_ev_charging_validated.csv"
)

df = pd.read_csv(DATA_PATH, low_memory=False)

print("\nFINAL EV DATASET COLUMN REVIEW")
print("=" * 50)

for i, col in enumerate(df.columns, start=1):
    print(f"{i:02d}. {col}")

print("\nDATASET SHAPE:", df.shape)

print("\nVALIDATION STATUS:")
print(df["point_validation_status"].value_counts(dropna=False))