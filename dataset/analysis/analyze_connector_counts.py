
from pathlib import Path
import pandas as pd
import re

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "preprocessing"
    / "india_ev_charging_validated.csv"
)

df = pd.read_csv(DATA_PATH, low_memory=False)

# Select records requiring verification
df = df[
    df["point_validation_status"]
    == "requires_source_verification"
].copy()

def extract_connector_quantities(value):
    """
    Extract explicit quantities such as x32 or x100.
    Do not assume that missing quantities mean one point.
    """
    if pd.isna(value):
        return None

    quantities = re.findall(r"[xX]\s*(\d+)", str(value))

    if not quantities:
        return None

    return sum(int(q) for q in quantities)

df["connector_explicit_quantity"] = (
    df["connectors"].apply(extract_connector_quantities)
)

# Display records where connector quantities are available
result = df[
    df["connector_explicit_quantity"].notna()
].copy()

print("\nCONNECTOR QUANTITY ANALYSIS")
print("---------------------------")

print("Records requiring verification:", len(df))
print("Records with explicit connector quantities:", len(result))

print("\nSample comparison:")

columns = [
    "name",
    "connectors",
    "n_points",
    "ac_points",
    "dc_points",
    "connector_explicit_quantity"
]

print(
    result[columns].head(25).to_string(index=False)
)

print("\nConnector quantity statistics:")
print(result["connector_explicit_quantity"].describe())
