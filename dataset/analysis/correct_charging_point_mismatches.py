
from pathlib import Path
import pandas as pd

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "real_world"
    / "india_ev_charging_station1.csv"
)

OUTPUT_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "preprocessing"
    / "india_ev_charging_validated.csv"
)

# Load original dataset
df = pd.read_csv(DATA_PATH, low_memory=False)

print("Original dataset loaded:", len(df))

# Preserve original values
for column in ["n_points", "ac_points", "dc_points"]:
    df[f"{column}_original"] = df[column]

# Convert point counts to numeric
for column in ["n_points", "ac_points", "dc_points"]:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Check original mismatch records
complete = df[["n_points", "ac_points", "dc_points"]].notna().all(axis=1)

original_mismatch = (
    complete
    & (df["n_points"] != df["ac_points"] + df["dc_points"])
)

print("Original complete-count mismatches:", original_mismatch.sum())

# Create validation status
df["point_validation_status"] = "valid"

df.loc[original_mismatch, "point_validation_status"] = (
    "requires_source_verification"
)

# Calculate total only when it is missing and both components exist
can_calculate_total = (
    df["n_points"].isna()
    & df["ac_points"].notna()
    & df["dc_points"].notna()
)

df.loc[can_calculate_total, "n_points"] = (
    df.loc[can_calculate_total, "ac_points"]
    + df.loc[can_calculate_total, "dc_points"]
)

df.loc[
    can_calculate_total,
    "point_validation_status"
] = "total_calculated_from_ac_dc"

# Final consistency check
complete_after = df[
    ["n_points", "ac_points", "dc_points"]
].notna().all(axis=1)

remaining_mismatch = (
    complete_after
    & (df["n_points"] != df["ac_points"] + df["dc_points"])
)

df.loc[
    remaining_mismatch,
    "point_validation_status"
] = "requires_source_verification"

# Save separate validated copy
df.to_csv(
    OUTPUT_PATH,
    index=False,
    encoding="utf-8-sig"
)

print("\nCHARGING POINT VALIDATION COMPLETED")
print("-----------------------------------")
print("Total records:", len(df))
print("Original mismatches:", original_mismatch.sum())
print("Missing totals calculated:", can_calculate_total.sum())
print("Remaining mismatches:", remaining_mismatch.sum())
print("Output saved at:", OUTPUT_PATH)
