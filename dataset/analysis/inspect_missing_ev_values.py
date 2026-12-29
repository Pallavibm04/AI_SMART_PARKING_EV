
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "real_world"
    / "india_ev_charging_station1.csv"
)

df = pd.read_csv(DATA_PATH, low_memory=False)

print("\n===== GEOGRAPHICAL DATA QUALITY ANALYSIS =====")

print("\n1. State distribution:")
print(df["state_source"].value_counts(dropna=False))

print("\n2. City source distribution:")
print(df["city_source"].value_counts(dropna=False))

print("\n3. Geographical mismatch distribution:")
print(df["mismatch_type"].value_counts(dropna=False))

print("\n4. Review reason distribution:")
print(df["review_reason"].value_counts(dropna=False))

print("\n5. Sample records with geographical mismatches:")

mismatch_records = df[
    df["mismatch_type"].notna()
    & (df["mismatch_type"].astype(str).str.strip() != "")
]

columns = [
    "name",
    "state_clean",
    "district",
    "city_clean",
    "address",
    "lat",
    "lng",
    "mismatch_type",
    "review_reason"
]

print(
    mismatch_records[
        [c for c in columns if c in df.columns]
    ].head(20).to_string(index=False)
)

print("\nTotal records:", len(df))
print("Records flagged for mismatch:", len(mismatch_records))
