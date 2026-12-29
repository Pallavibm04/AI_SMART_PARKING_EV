import pandas as pd
from pathlib import Path

# ==========================================
# PATH CONFIGURATION
# ==========================================

INPUT_PATH = Path(
    "dataset/real_world/cleaned_ev_charging_stations.csv"
)

OUTPUT_PATH = Path(
    "dataset/final/final_ev_charging_stations.csv"
)

# ==========================================
# LOAD DATASET
# ==========================================

df = pd.read_csv(INPUT_PATH)

print("Original Dataset Shape:", df.shape)

# ==========================================
# REMOVE UNUSABLE COLUMNS
# ==========================================

columns_to_drop = ["url", "phone"]

df.drop(
    columns=columns_to_drop,
    inplace=True,
    errors="ignore"
)

# ==========================================
# REMOVE EXACT DUPLICATES
# ==========================================

df.drop_duplicates(inplace=True)

# ==========================================
# STANDARDIZE TEXT COLUMNS
# ==========================================

text_columns = df.select_dtypes(
    include=["object"]
).columns

for column in text_columns:

    df[column] = df[column].astype("string").str.strip()

    df[column] = df[column].replace("", pd.NA)

# ==========================================
# VALIDATE GEOGRAPHICAL COORDINATES
# ==========================================

df.loc[
    ~df["lat"].between(-90, 90),
    "lat"
] = pd.NA

df.loc[
    ~df["lng"].between(-180, 180),
    "lng"
] = pd.NA

# ==========================================
# VALIDATE NUMERICAL INFRASTRUCTURE VALUES
# ==========================================

numeric_columns = [
    "max_power_kw",
    "ac_points",
    "dc_points",
    "n_points"
]

for column in numeric_columns:

    df.loc[df[column] < 0, column] = pd.NA

# ==========================================
# SAVE FINAL DATASET
# ==========================================

OUTPUT_PATH.parent.mkdir(
    parents=True,
    exist_ok=True
)

df.to_csv(
    OUTPUT_PATH,
    index=False
)

# ==========================================
# FINAL REPORT
# ==========================================

print("\n========== PREPROCESSING REPORT ==========")

print("Final Dataset Shape:", df.shape)

print("Duplicate Rows:", df.duplicated().sum())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nFinal Dataset Saved Successfully:")
print(OUTPUT_PATH)