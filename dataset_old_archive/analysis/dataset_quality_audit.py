
import pandas as pd
import numpy as np
from pathlib import Path

# =====================================
# LOAD DATASET
# =====================================

DATA_PATH = "dataset/final/final_ev_charging_stations.csv"

df = pd.read_csv(DATA_PATH)

print("\n========== DATASET QUALITY AUDIT ==========")

print("\n1. DATASET OVERVIEW")
print("Total records:", len(df))
print("Total columns:", len(df.columns))
print("Column names:", list(df.columns))

# =====================================
# 2. MISSING VALUES
# =====================================

print("\n2. MISSING VALUE ANALYSIS")

missing = pd.DataFrame({
    "Missing_Count": df.isnull().sum(),
    "Missing_Percentage": (
        df.isnull().sum() / len(df) * 100
    ).round(2)
})

print(missing.to_string())

# =====================================
# 3. EXACT DUPLICATES
# =====================================

print("\n3. DUPLICATE ANALYSIS")

print("Exact duplicate rows:", df.duplicated().sum())

# =====================================
# 4. COORDINATE VALIDATION
# =====================================

print("\n4. COORDINATE VALIDATION")

invalid_lat = (
    df["lat"].notna()
    & ~df["lat"].between(-90, 90)
)

invalid_lng = (
    df["lng"].notna()
    & ~df["lng"].between(-180, 180)
)

# Broad India bounding-box check, not proof of location accuracy
outside_india_bounds = (
    df["lat"].notna()
    & df["lng"].notna()
    & ~(
        df["lat"].between(6, 38)
        & df["lng"].between(68, 98)
    )
)

print("Invalid latitude values:", invalid_lat.sum())
print("Invalid longitude values:", invalid_lng.sum())
print("Coordinates outside broad India bounds:",
      outside_india_bounds.sum())

# =====================================
# 5. NUMERIC VALUE VALIDATION
# =====================================

print("\n5. NUMERIC VALUE VALIDATION")

numeric_columns = [
    "max_power_kw",
    "ac_points",
    "dc_points",
    "n_points"
]

for column in numeric_columns:

    if column in df.columns:

        negative_count = (
            pd.to_numeric(df[column], errors="coerce") < 0
        ).sum()

        print(f"{column} negative values:", negative_count)

# =====================================
# 6. CATEGORY CONSISTENCY
# =====================================

print("\n6. CATEGORY ANALYSIS")

category_columns = [
    "state",
    "city",
    "operator",
    "network",
    "access"
]

for column in category_columns:

    if column in df.columns:

        print(f"\n{column}")
        print("Unique values:", df[column].nunique())
        print("Blank strings:",
              df[column].astype("string").str.strip().eq("").sum())

# =====================================
# 7. REPEATED COORDINATES
# =====================================

print("\n7. REPEATED COORDINATE ANALYSIS")

coordinate_counts = (
    df.dropna(subset=["lat", "lng"])
    .groupby(["lat", "lng"])
    .size()
)

repeated = coordinate_counts[coordinate_counts > 1]

print("Repeated coordinate groups:", len(repeated))
print("Records in repeated groups:", repeated.sum())

# =====================================
# 8. SAVE AUDIT REPORT
# =====================================

output_dir = Path("dataset/analysis")
output_dir.mkdir(parents=True, exist_ok=True)

missing.to_csv(
    output_dir / "dataset_missing_value_audit.csv"
)

summary = pd.DataFrame({
    "Metric": [
        "Total records",
        "Total columns",
        "Exact duplicate rows",
        "Invalid latitude",
        "Invalid longitude",
        "Outside broad India bounds",
        "Repeated coordinate groups",
        "Records in repeated coordinate groups"
    ],
    "Value": [
        len(df),
        len(df.columns),
        int(df.duplicated().sum()),
        int(invalid_lat.sum()),
        int(invalid_lng.sum()),
        int(outside_india_bounds.sum()),
        len(repeated),
        int(repeated.sum())
    ]
})

summary.to_csv(
    output_dir / "dataset_quality_summary.csv",
    index=False
)

print("\n========== AUDIT COMPLETED ==========")
print("Audit reports saved in:", output_dir)
