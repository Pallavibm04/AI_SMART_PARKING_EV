
import pandas as pd

input_path = "dataset/final/final_ev_charging_stations.csv"
output_path = "dataset/final/numerical_cleaned_ev_stations.csv"

df = pd.read_csv(input_path)

print("========== NUMERICAL DATA CLEANING ==========")
print("Original records:", len(df))

numeric_columns = [
    "max_power_kw",
    "ac_points",
    "dc_points",
    "n_points",
    "n_sources"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

for col in numeric_columns:
    df.loc[df[col] < 0, col] = pd.NA

complete = df["ac_points"].notna() & df["dc_points"].notna()

df["validated_n_points"] = pd.NA

df.loc[complete, "validated_n_points"] = (
    df.loc[complete, "ac_points"] +
    df.loc[complete, "dc_points"]
)

df["point_count_mismatch"] = False

compare_rows = (
    complete &
    df["n_points"].notna() &
    df["validated_n_points"].notna()
)

df.loc[compare_rows, "point_count_mismatch"] = (
    df.loc[compare_rows, "n_points"].to_numpy()
    != df.loc[compare_rows, "validated_n_points"].to_numpy()
)
print("\nNumerical cleaning summary:")
print("Total records:", len(df))
print("Point count mismatches:", df["point_count_mismatch"].sum())
print("Validated totals available:", df["validated_n_points"].notna().sum())

df.to_csv(output_path, index=False)

print("\nSaved cleaned dataset:", output_path)
