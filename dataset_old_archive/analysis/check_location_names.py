import pandas as pd

DATA_PATH = "dataset/final/final_ev_charging_stations.csv"

df = pd.read_csv(DATA_PATH)

print("\n========== CITY NAME ANALYSIS ==========")

city_counts = (
    df["city"]
    .dropna()
    .value_counts()
)

print("\nCities containing Bangalore or Bengaluru:")

print(
    city_counts[
        city_counts.index.str.contains(
            "bangalore|bengaluru",
            case=False,
            regex=True
        )
    ]
)

print("\nCities containing Delhi:")

print(
    city_counts[
        city_counts.index.str.contains(
            "delhi",
            case=False,
            regex=True
        )
    ]
)

print("\n========== STATE NAME ANALYSIS ==========")

print(
    df["state"]
    .dropna()
    .value_counts()
    .head(20)
)

print("\nLocation analysis completed.")