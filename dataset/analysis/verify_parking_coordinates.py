
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "parking"
    / "parking_finall.csv"
)

df = pd.read_csv(DATA_PATH)

df["latitude_approx"] = pd.to_numeric(
    df["latitude_approx"], errors="coerce"
)

df["longitude_approx"] = pd.to_numeric(
    df["longitude_approx"], errors="coerce"
)

print("\nPARKING COORDINATE CONSISTENCY CHECK")
print("=" * 55)

summary = (
    df.groupby("location")
    .agg(
        records=("parking_id", "count"),
        unique_latitudes=("latitude_approx", "nunique"),
        unique_longitudes=("longitude_approx", "nunique"),
        latitude=("latitude_approx", "first"),
        longitude=("longitude_approx", "first"),
    )
    .reset_index()
)

print(summary.to_string(index=False))

print("\nTOTAL UNIQUE LOCATIONS:", df["location"].nunique())

print(
    "\nLocations with inconsistent coordinates:",
    len(summary[
        (summary["unique_latitudes"] > 1) |
        (summary["unique_longitudes"] > 1)
    ])
)
