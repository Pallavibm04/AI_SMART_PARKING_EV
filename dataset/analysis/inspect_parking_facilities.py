
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "parking"
    / "parking_finall.csv"
)

df = pd.read_csv(DATA_PATH)

print("\nPARKING FACILITY ANALYSIS")
print("=" * 45)

print("Total parking records:", len(df))

print("\nUnique parking IDs:")
print(df["parking_id"].nunique())

print("\nUnique parking locations:")
print(df["location"].nunique())

print("\nRecords per parking location:")
print(
    df.groupby("location")
    .size()
    .sort_values(ascending=False)
)

print("\nPARKING ID AND LOCATION MAPPING:")
print(
    df.groupby("location")["parking_id"]
    .nunique()
)

print("\nDATE AND TIME SLOT INFORMATION:")
print("Unique dates:", df["date"].nunique())
print("Unique time slots:", df["time_slot"].nunique())

print("\nSAMPLE RECORDS:")
print(
    df[
        ["parking_id", "location", "date", "time_slot"]
    ].head(15).to_string(index=False)
)
