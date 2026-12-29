
import pandas as pd
import os

input_path = "dataset/final/numerical_cleaned_ev_stations.csv"
output_path = "dataset/analysis/numerical_quality_summary.csv"

df = pd.read_csv(input_path)

print("========== NUMERICAL DATA QUALITY REPORT ==========")

# Basic dataset information
print("\n1. DATASET INFORMATION")
print("Total records:", len(df))
print("Total columns:", len(df.columns))

# Missing numerical values
numeric_columns = [
    "max_power_kw",
    "ac_points",
    "dc_points",
    "n_points",
    "validated_n_points"
]

print("\n2. MISSING NUMERICAL VALUES")
print(df[numeric_columns].isna().sum().to_string())

# Negative values
print("\n3. NEGATIVE VALUES")
print((df[numeric_columns] < 0).sum().to_string())

# AC/DC point mismatches
print("\n4. POINT COUNT INCONSISTENCIES")
print("Mismatch records:", df["point_count_mismatch"].sum())

# High-power records
high_power = df[df["max_power_kw"] > 150]
print("\n5. HIGH POWER RECORDS")
print("Records above 150 kW:", len(high_power))

# Save summary
summary = pd.DataFrame({
    "Metric": [
        "Total Records",
        "Total Columns",
        "Point Count Mismatches",
        "High Power Records Above 150 kW"
    ],
    "Value": [
        len(df),
        len(df.columns),
        int(df["point_count_mismatch"].sum()),
        len(high_power)
    ]
})

summary.to_csv(output_path, index=False)

print("\nReport saved successfully:", output_path)
