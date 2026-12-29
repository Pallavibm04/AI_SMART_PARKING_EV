
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "parking"
    / "parking_finall.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "dataset" / "final"
OUTPUT_PATH = OUTPUT_DIR / "parking_facilities.csv"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT_PATH)

# Convert coordinates to numeric
df["latitude_approx"] = pd.to_numeric(
    df["latitude_approx"], errors="coerce"
)

df["longitude_approx"] = pd.to_numeric(
    df["longitude_approx"], errors="coerce"
)

# Create one record per physical parking location
facilities = (
    df.groupby("location", as_index=False)
    .agg(
        latitude=("latitude_approx", "first"),
        longitude=("longitude_approx", "first"),
        observation_count=("parking_id", "count"),
        total_slots=("total_slots", "median"),
        price_per_hour=("price_per_hour", "median"),
    )
)

# Assign facility IDs
facilities.insert(
    0,
    "facility_id",
    [f"FAC{i:03d}" for i in range(1, len(facilities) + 1)]
)

facilities.to_csv(OUTPUT_PATH, index=False)

print("\nPARKING FACILITIES DATASET CREATED")
print("=" * 50)

print("Unique facilities:", len(facilities))
print("Original observations:", len(df))
print("Output:", OUTPUT_PATH)

print("\nFACILITY DETAILS:")
print(facilities.to_string(index=False))
