import pandas as pd

# Dataset path
DATA_PATH = "dataset/real_world/cleaned_ev_charging_stations.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)

print("\n========== DATASET OVERVIEW ==========")

print("Dataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\n========== DATA TYPES ==========")

print(df.dtypes)

print("\n========== MISSING VALUES ==========")

missing = df.isnull().sum()

missing_report = pd.DataFrame({
    "Missing Values": missing,
    "Missing Percentage": (missing / len(df)) * 100
})

print(missing_report.sort_values(
    by="Missing Percentage",
    ascending=False
).round(2))

print("\n========== DUPLICATE ANALYSIS ==========")

print("Duplicate Rows:", df.duplicated().sum())

print("\n========== CHARGING INFRASTRUCTURE ==========")

print("AC Points:", df["ac_points"].sum())

print("DC Points:", df["dc_points"].sum())

print("Total Recorded Charging Points:", df["n_points"].sum())

print(
    "Stations with Power Information:",
    df["max_power_kw"].notna().sum()
)

print("\n========== GEOGRAPHICAL ANALYSIS ==========")

print("States:", df["state"].nunique())

print("Cities:", df["city"].nunique())

print("\n========== DATASET INSPECTION COMPLETED ==========")