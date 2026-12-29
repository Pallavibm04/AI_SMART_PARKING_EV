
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

city_pune = df[
    df["city_clean"].astype(str).str.strip().str.lower() == "pune"
]

bbox_pune = df[df["in_pune_bbox_approx"] == 1] if "in_pune_bbox_approx" in df.columns else pd.DataFrame()

print("\nPUNE STATION SELECTION REVIEW")
print("=" * 45)

print("City-based Pune records:", len(city_pune))
print("Geographical-boundary records:", len(bbox_pune))

print("\nCITY-BASED PUNE COORDINATE RANGE")
print(city_pune[["lat", "lng"]].describe())

print("\nGEOGRAPHICAL-BOUNDARY COORDINATE RANGE")
if not bbox_pune.empty:
    print(bbox_pune[["lat", "lng"]].describe())

print("\nSAMPLE RECORDS INSIDE BOUNDARY BUT NOT CITY=PUNE")

if not bbox_pune.empty:
    other_records = bbox_pune[
        bbox_pune["city_clean"].astype(str).str.strip().str.lower() != "pune"
    ]

    print(
        other_records[
            ["name", "state_clean", "district", "city_clean", "lat", "lng"]
        ].head(15).to_string(index=False)
    )
