
from pathlib import Path
import pandas as pd
import re

# --------------------------------
# 1. Project paths
# --------------------------------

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
    / "analysis"
    / "geographical_quality_report.xlsx"
)

# --------------------------------
# 2. Load original dataset
# --------------------------------

df = pd.read_csv(DATA_PATH, low_memory=False)

print("Dataset loaded successfully!")
print("Total records:", len(df))

# --------------------------------
# 3. Create quality summary
# --------------------------------

summary = pd.DataFrame({
    "Quality Check": [
        "Total EV stations",
        "Missing city names",
        "Missing charging power",
        "Missing coordinates",
        "Charging point mismatches",
        "Incomplete charging point information",
        "Very high point count",
        "Power requiring verification"
    ],

    "Record Count": [
        len(df),
        df["city_clean"].isna().sum(),
        df["max_power_kw"].isna().sum(),
        df[["lat", "lng"]].isna().any(axis=1).sum(),
        df["mismatch_type"].notna().sum(),
        df["review_reason"].fillna("").str.contains(
            "points_incomplete"
        ).sum(),
        df["review_reason"].fillna("").str.contains(
            "very_high_point_count"
        ).sum(),
        df["review_reason"].fillna("").str.contains(
            "power_verify"
        ).sum()
    ]
})

# --------------------------------
# 4. Clean Excel-incompatible characters
# --------------------------------

def clean_excel_text(value):

    if isinstance(value, str):
        return re.sub(
            r"[\x00-\x08\x0B\x0C\x0E-\x1F]",
            "",
            value
        )

    return value


# Create a separate copy for Excel export
export_df = df.copy()

# Clean text columns without modifying original dataset
for column in export_df.select_dtypes(include=["object"]).columns:

    export_df[column] = export_df[column].map(clean_excel_text)

# --------------------------------
# 5. Generate report
# --------------------------------

missing_cities = export_df[
    export_df["city_clean"].isna()
].copy()

point_mismatches = export_df[
    export_df["mismatch_type"].notna()
].copy()

# --------------------------------
# 6. Export Excel workbook
# --------------------------------

with pd.ExcelWriter(
    OUTPUT_PATH,
    engine="openpyxl"
) as writer:

    summary.to_excel(
        writer,
        sheet_name="Quality Summary",
        index=False
    )

    missing_cities.to_excel(
        writer,
        sheet_name="Missing Cities",
        index=False
    )

    point_mismatches.to_excel(
        writer,
        sheet_name="Point Mismatches",
        index=False
    )

# --------------------------------
# 7. Display results
# --------------------------------

print("\nGeographical Quality Report Created Successfully!")

print("Total EV stations:", len(df))
print("Missing city records:", len(missing_cities))
print("Point mismatch records:", len(point_mismatches))

print("\nReport saved at:")
print(OUTPUT_PATH)
