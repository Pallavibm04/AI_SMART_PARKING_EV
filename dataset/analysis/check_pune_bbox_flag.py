
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

files = {
    "Validated dataset": (
        PROJECT_ROOT / "dataset" / "preprocessing"
        / "india_ev_charging_validated.csv"
    ),
    "Final dataset": (
        PROJECT_ROOT / "dataset" / "final"
        / "ev_charging_stations_final.csv"
    ),
}

for label, path in files.items():
    print(f"\n{label}")
    print("-" * 45)

    df = pd.read_csv(path, low_memory=False)

    print("Shape:", df.shape)

    if "in_pune_bbox_approx" in df.columns:
        print("Flag values:")
        print(df["in_pune_bbox_approx"].value_counts(dropna=False))
    else:
        print("in_pune_bbox_approx column is MISSING")

    if "city_clean" in df.columns:
        print(
            "City Pune records:",
            df["city_clean"].astype(str).str.strip().str.lower().eq("pune").sum()
        )
