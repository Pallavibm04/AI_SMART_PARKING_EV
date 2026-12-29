import pandas as pd

DATA_PATH = "dataset/final/final_ev_charging_stations.csv"

df = pd.read_csv(DATA_PATH)

# Identify repeated coordinate pairs
duplicates = df[
    df.duplicated(
        subset=["lat", "lng"],
        keep=False
    )
].copy()

duplicates = duplicates.sort_values(
    by=["lat", "lng"]
)

print("\n========== REPEATED COORDINATES ==========")

print("Records with repeated coordinates:", len(duplicates))

print(
    "\nNumber of repeated coordinate groups:",
    duplicates.groupby(["lat", "lng"]).ngroups
)

print("\nRepeated station details:")

columns = [
    "name",
    "operator",
    "city",
    "state",
    "lat",
    "lng",
    "connectors",
    "max_power_kw"
]

print(duplicates[columns].to_string(index=False))

print("\n========== ANALYSIS COMPLETED ==========")