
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
df = df[
    df["point_validation_status"]
    == "requires_source_verification"
].copy()

# Count listed sources
df["source_count"] = (
    df["sources"]
    .fillna("")
    .apply(
        lambda x: len([
            item for item in x.split(";")
            if item.strip()
        ])
    )
)

print("\nSOURCE AVAILABILITY ANALYSIS")
print("----------------------------")

print("\nRecords by source count:")
print(df["source_count"].value_counts().sort_index())

print("\nRecords with one source:")
print((df["source_count"] == 1).sum())

print("\nRecords with multiple sources:")
print((df["source_count"] > 1).sum())

print("\nRecords without source information:")
print((df["source_count"] == 0).sum())

print("\nSample records with multiple sources:")

columns = [
    "name",
    "n_points",
    "ac_points",
    "dc_points",
    "sources"
]

print(
    df[df["source_count"] > 1][columns]
    .head(15)
    .to_string(index=False)
)
