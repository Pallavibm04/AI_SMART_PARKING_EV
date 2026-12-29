import pandas as pd
from pathlib import Path

INPUT_PATH = Path(
    "dataset/final/final_ev_charging_stations.csv"
)

OUTPUT_PATH = Path(
    "dataset/final/final_ev_charging_stations.csv"
)

df = pd.read_csv(INPUT_PATH)

# Preserve original city names
df["city_original"] = df["city"]

# Create standardized city names
df["city_standardized"] = (
    df["city"]
    .astype("string")
    .str.strip()
    .str.replace(r"`+", "", regex=True)
    .str.replace(r"\s+", " ", regex=True)
)

# Correct verified spelling and capitalization variants
city_mapping = {
    "bangalore": "Bengaluru",
    "bengaluru": "Bengaluru",
    "new delhi": "New Delhi",
    "newdelhi": "New Delhi"
}

df["city_standardized"] = (
    df["city_standardized"]
    .str.lower()
    .map(city_mapping)
    .fillna(df["city_standardized"])
)

# Preserve readable capitalization for mapped values
df.loc[
    df["city_standardized"].str.lower() == "bengaluru",
    "city_standardized"
] = "Bengaluru"

df.loc[
    df["city_standardized"].str.lower() == "new delhi",
    "city_standardized"
] = "New Delhi"

print("Original city count:", df["city"].nunique())
print("Standardized city count:", df["city_standardized"].nunique())

print("\nBengaluru records:")
print(
    df[df["city_standardized"] == "Bengaluru"]
    .shape[0]
)

print("\nNew Delhi records:")
print(
    df[df["city_standardized"] == "New Delhi"]
    .shape[0]
)

# Save updated dataset
df.to_csv(OUTPUT_PATH, index=False)

print("\nLocation standardization completed.")