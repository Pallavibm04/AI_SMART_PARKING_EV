
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "final"
    / "ev_charging_stations_final.csv"
)

df = pd.read_csv(DATA_PATH, low_memory=False)

# Select records inside the approximate Pune boundary
pune_df = df[df["in_pune_bbox_approx"] == 1].copy()

print("\nPUNE BOUNDARY RECORD REVIEW")
print("=" * 50)

print("Total records:", len(pune_df))

print("\nSTATE DISTRIBUTION:")
print(pune_df["state_clean"].value_counts(dropna=False))

print("\nCITY DISTRIBUTION:")
print(pune_df["city_clean"].value_counts(dropna=False).head(20))

print("\nDISTRICT DISTRIBUTION:")
print(pune_df["district"].value_counts(dropna=False).head(20))

print("\nSAMPLE STATIONS:")
columns = [
    "name",
    "state_clean",
    "district",
    "city_clean",
    "lat",
    "lng"
]

print(pune_df[columns].head(20).to_string(index=False))
