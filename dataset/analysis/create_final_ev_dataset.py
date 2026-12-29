
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "preprocessing"
    / "india_ev_charging_validated.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "dataset" / "final"
OUTPUT_PATH = OUTPUT_DIR / "ev_charging_stations_final.csv"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load validated EV dataset
df = pd.read_csv(INPUT_PATH, low_memory=False)

# Select useful station, location, charging and validation columns
selected_columns = [
    "name",
    "operator",
    "network",
    "state_clean",
    "district",
    "city_clean",
    "in_pune_bbox_approx",
    "address",
    "postcode",
    "lat",
    "lng",
    "connectors",
    "connector_types",
    "max_power_kw",
    "ac_points",
    "dc_points",
    "n_points",
    "n_points_original",
    "ac_points_original",
    "dc_points_original",
    "point_validation_status",
    "access_clean",
    "pricing_type",
    "price_inr_per_kwh",
    "price_min_inr_per_kwh",
    "price_max_inr_per_kwh",
    "sources",
    "n_sources",
    "last_updated_clean",
    "analysis_include",
    "live_availability_available",
    "live_status_available",
]

# Check for missing required columns
missing_columns = [
    col for col in selected_columns if col not in df.columns
]

if missing_columns:
    raise ValueError(f"Missing columns in input dataset: {missing_columns}")

# Create final dataset
final_df = df[selected_columns].copy()

# Preserve original values and all records.
# Do not guess or automatically correct inconsistent counts.

final_df.to_csv(OUTPUT_PATH, index=False)

print("\nFINAL EV DATASET CREATED")
print("=" * 45)
print("Records:", len(final_df))
print("Columns:", len(final_df.columns))
print("Output:", OUTPUT_PATH)

print("\nVALIDATION STATUS:")
print(final_df["point_validation_status"].value_counts())

print("\nPUNE GEOGRAPHICAL FLAG:")
print(final_df["in_pune_bbox_approx"].value_counts(dropna=False))

print("\nLIVE AVAILABILITY:")
print(final_df["live_availability_available"].value_counts())

print("\nLIVE STATUS:")
print(final_df["live_status_available"].value_counts())
