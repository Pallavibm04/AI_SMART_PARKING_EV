
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "final"
    / "ev_charging_stations_final.csv"
)

OUTPUT_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "final"
    / "pune_ev_charging_stations.csv"
)

df = pd.read_csv(INPUT_PATH, low_memory=False)

# Select approximate Pune geographical boundary records
pune_df = df[
    (df["in_pune_bbox_approx"] == 1) &
    (df["state_clean"] == "Maharashtra") &
    (df["district"].astype(str).str.strip().str.lower() == "pune")
].copy()

# Remove records without valid coordinates
pune_df = pune_df.dropna(subset=["lat", "lng"])

# Preserve all other station information
pune_df.to_csv(OUTPUT_PATH, index=False)

print("\nPUNE EV DATASET CREATED")
print("=" * 40)

print("Total stations:", len(pune_df))
print("Output:", OUTPUT_PATH)

print("\nCITY DISTRIBUTION:")
print(pune_df["city_clean"].value_counts(dropna=False))

print("\nVALIDATION STATUS:")
print(pune_df["point_validation_status"].value_counts())
