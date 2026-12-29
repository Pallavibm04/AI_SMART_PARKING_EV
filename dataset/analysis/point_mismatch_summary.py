
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "preprocessing"
    / "india_ev_charging_validated.csv"
)

OUTPUT_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "analysis"
    / "point_mismatch_summary.csv"
)

df = pd.read_csv(DATA_PATH, low_memory=False)

# Select unresolved mismatches
df = df[
    df["point_validation_status"]
    == "requires_source_verification"
].copy()

# Calculate total AC + DC points
df["calculated_points"] = (
    df["ac_points"] + df["dc_points"]
)

df["difference"] = (
    df["n_points"] - df["calculated_points"]
)

# Categorise mismatches
df["mismatch_category"] = df["difference"].apply(
    lambda x: (
        "Total lower than AC + DC" if x < 0
        else "Total higher than AC + DC" if x > 0
        else "Equal"
    )
)

print("\nPOINT MISMATCH SUMMARY")
print("----------------------")

print("\nMismatch category counts:")
print(df["mismatch_category"].value_counts())

print("\nDifference statistics:")
print(df["difference"].describe())

print("\nMismatch counts by state:")
print(
    df.groupby("state_clean").size()
    .sort_values(ascending=False)
    .head(15)
)

# Save detailed summary
df.to_csv(OUTPUT_PATH, index=False, encoding="utf-8-sig")

print("\nSummary saved at:")
print(OUTPUT_PATH)
