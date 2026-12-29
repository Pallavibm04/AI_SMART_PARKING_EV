import pandas as pd

# Load the original real-world dataset
file_path = "dataset/real_world/india_ev_charging_stations.csv"

df = pd.read_csv(file_path)

print("Original Dataset Shape:", df.shape)

# 1. Remove duplicate records
df = df.drop_duplicates()

# 2. Remove records without valid coordinates
df = df.dropna(subset=["lat", "lng"])

# 3. Check valid latitude and longitude
df = df[
    df["lat"].between(-90, 90) &
    df["lng"].between(-180, 180)
]

# 4. Remove records without station names
df = df.dropna(subset=["name"])

# 5. Clean text columns
text_columns = [
    "name", "operator", "network", "state",
    "district", "city", "address", "connectors"
]

for col in text_columns:
    df[col] = df[col].astype("string").str.strip()

# 6. Keep missing values as missing
# Do not invent charger information.

# 7. Save cleaned dataset
output_path = "dataset/real_world/cleaned_ev_charging_stations.csv"

df.to_csv(output_path, index=False)

# Display cleaning results
print("\n========== CLEANING REPORT ==========")

print("Original Records:", 30601)
print("Cleaned Records:", len(df))
print("Removed Records:", 30601 - len(df))

print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nCleaned Dataset Shape:", df.shape)

print("\nCleaned dataset saved successfully!")