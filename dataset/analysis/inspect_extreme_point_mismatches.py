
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

# Select unresolved records
df = df[
    df["point_validation_status"]
    == "requires_source_verification"
].copy()

# Calculate discrepancy
df["calculated_points"] = df["ac_points"] + df["dc_points"]

df["difference"] = (
    df["n_points"] - df["calculated_points"]
)

df["absolute_difference"] = df["difference"].abs()

# Show 20 largest discrepancies
extreme = df.nlargest(20, "absolute_difference")

columns = [
    "name",
    "operator",
    "network",
    "state_clean",
    "city_clean",
    "connectors",
    "n_points",
    "ac_points",
    "dc_points",
    "calculated_points",
    "difference",
    "sources"
]

print("\nTOP 20 EXTREME CHARGING POINT MISMATCHES")
print("---------------------------------------")

print(
    extreme[
        [c for c in columns if c in extreme.columns]
    ].to_string(index=False)
)
