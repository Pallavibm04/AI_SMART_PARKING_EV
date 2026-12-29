import pandas as pd

DATA_PATH = "dataset/final/final_ev_charging_stations.csv"

df = pd.read_csv(DATA_PATH)

print("\n========== COORDINATE ANALYSIS ==========")

print("Total records:", len(df))

print("Missing latitude:", df["lat"].isna().sum())
print("Missing longitude:", df["lng"].isna().sum())

print("\nLatitude range:")
print(df["lat"].min(), "to", df["lat"].max())

print("\nLongitude range:")
print(df["lng"].min(), "to", df["lng"].max())

print("\nDuplicate coordinate pairs:")
print(df.duplicated(subset=["lat", "lng"]).sum())

print("\nUnique coordinate pairs:")
print(df.drop_duplicates(subset=["lat", "lng"]).shape[0])

print("\n========== ANALYSIS COMPLETED ==========")