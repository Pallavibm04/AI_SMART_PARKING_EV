
import pandas as pd

# =====================================
# LOAD DATASET
# =====================================

DATA_PATH = "dataset/final/final_ev_charging_stations.csv"

df = pd.read_csv(DATA_PATH)

# =====================================
# FIND MISSING CITY RECORDS
# =====================================

missing_city = df[df["city"].isna()].copy()

print("\n========== MISSING CITY INVESTIGATION ==========")

print("Total records:", len(df))
print("Missing city records:", len(missing_city))

# =====================================
# CHECK AVAILABLE LOCATION INFORMATION
# =====================================

print("\n========== AVAILABLE LOCATION DETAILS ==========")

columns = [
    "name",
    "operator",
    "state",
    "district",
    "address",
    "lat",
    "lng"
]

print("\nSample records with missing city:\n")

print(
    missing_city[columns]
    .head(30)
    .to_string(index=False)
)

# =====================================
# CHECK ADDRESS AVAILABILITY
# =====================================

print("\n========== ADDRESS AVAILABILITY ==========")

print(
    "Missing city but address available:",
    missing_city["address"].notna().sum()
)

print(
    "Missing city and address missing:",
    missing_city["address"].isna().sum()
)

print(
    "Missing city but district available:",
    missing_city["district"].notna().sum()
)

print(
    "Missing city but state available:",
    missing_city["state"].notna().sum()
)

# =====================================
# STATE-WISE MISSING CITY COUNT
# =====================================

print("\n========== STATE-WISE MISSING CITY ==========")

print(
    missing_city["state"]
    .value_counts(dropna=False)
    .head(20)
    .to_string()
)

# =====================================
# SAVE INVESTIGATION REPORT
# =====================================

output_path = (
    "dataset/analysis/missing_city_records.csv"
)

missing_city[columns].to_csv(
    output_path,
    index=False
)

print("\nInvestigation report saved:", output_path)
print("Original dataset was not modified.")
