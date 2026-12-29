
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

# Select unresolved mismatches
mismatch_df = df[
    df["point_validation_status"]
    == "requires_source_verification"
].copy()

# Calculate difference
mismatch_df["calculated_points"] = (
    mismatch_df["ac_points"] + mismatch_df["dc_points"]
)

mismatch_df["difference"] = (
    mismatch_df["n_points"]
    - mismatch_df["calculated_points"]
)

print("\nREMAINING CHARGING POINT MISMATCHES")
print("-----------------------------------")

print("Total remaining mismatches:", len(mismatch_df))

print("\nMismatch difference distribution:")
print(mismatch_df["difference"].value_counts().head(20))

print("\nSample records:")

columns = [
    "name",
    "state_clean",
    "city_clean",
    "n_points",
    "ac_points",
    "dc_points",
    "calculated_points",
    "difference",
    "sources"
]

print(
    mismatch_df[
        [c for c in columns if c in mismatch_df.columns]
    ].head(20).to_string(index=False)
)
