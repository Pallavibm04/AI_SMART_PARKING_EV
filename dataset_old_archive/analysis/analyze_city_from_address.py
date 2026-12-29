
import pandas as pd
import re

# =====================================
# LOAD DATASET
# =====================================

DATA_PATH = "dataset/final/final_ev_charging_stations.csv"

df = pd.read_csv(DATA_PATH)

missing_city = df[
    df["city"].isna() & df["address"].notna()
].copy()

print("\n========== ADDRESS-BASED CITY ANALYSIS ==========")

print("Records with missing city but available address:",
      len(missing_city))

# =====================================
# IDENTIFY KNOWN CITY NAMES
# =====================================

known_cities = set(
    df["city_standardized"]
    .dropna()
    .astype(str)
    .str.strip()
)

known_cities = {
    city for city in known_cities
    if city and city.lower() != "nan"
}

# Sort longer names first to avoid shorter matches
known_cities = sorted(
    known_cities,
    key=len,
    reverse=True
)

# =====================================
# FIND POSSIBLE CITY NAMES IN ADDRESS
# =====================================

def find_city_candidates(address):

    if pd.isna(address):
        return []

    address = str(address).lower()

    matches = []

    for city in known_cities:

        pattern = (
            r"(?<![a-z])"
            + re.escape(city.lower())
            + r"(?![a-z])"
        )

        if re.search(pattern, address):
            matches.append(city)

    return matches


missing_city["city_candidates"] = (
    missing_city["address"].apply(find_city_candidates)
)

missing_city["candidate_count"] = (
    missing_city["city_candidates"].apply(len)
)

# =====================================
# DISPLAY RESULTS
# =====================================

print("\n========== CANDIDATE ANALYSIS ==========")

print(
    "Records with at least one candidate:",
    (missing_city["candidate_count"] > 0).sum()
)

print(
    "Records with exactly one candidate:",
    (missing_city["candidate_count"] == 1).sum()
)

print(
    "Records with multiple candidates:",
    (missing_city["candidate_count"] > 1).sum()
)

print(
    "Records with no candidate:",
    (missing_city["candidate_count"] == 0).sum()
)

# =====================================
# SHOW SAMPLE CANDIDATES
# =====================================

print("\n========== SAMPLE CANDIDATES ==========")

sample = missing_city[
    missing_city["candidate_count"] > 0
][[
    "name",
    "state",
    "district",
    "address",
    "city_candidates",
    "candidate_count"
]]

print(sample.head(40).to_string(index=False))

# =====================================
# SAVE INVESTIGATION REPORT
# =====================================

output_path = (
    "dataset/analysis/city_address_candidates.csv"
)

missing_city.to_csv(output_path, index=False)

print("\nReport saved:", output_path)
print("Original dataset was not modified.")
