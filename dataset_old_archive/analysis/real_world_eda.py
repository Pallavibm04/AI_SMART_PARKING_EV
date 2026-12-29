import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================
# LOAD FINAL DATASET
# ==========================================

DATA_PATH = "dataset/final/final_ev_charging_stations.csv"

df = pd.read_csv(DATA_PATH)

OUTPUT_DIR = Path("dataset/analysis/charts")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("Dataset Loaded:", df.shape)


# ==========================================
# 1. STATE-WISE STATION DISTRIBUTION
# ==========================================

state_counts = (
    df["state"]
    .dropna()
    .value_counts()
    .head(15)
)

plt.figure(figsize=(12, 6))

state_counts.sort_values().plot(
    kind="barh"
)

plt.title("Top 15 States by EV Charging Stations")
plt.xlabel("Number of Stations")
plt.ylabel("State")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "state_distribution.png")
plt.show()


# ==========================================
# 2. CITY-WISE STATION DISTRIBUTION
# ==========================================

city_counts = (
    df["city"]
    .dropna()
    .value_counts()
    .head(15)
)

plt.figure(figsize=(12, 6))

city_counts.sort_values().plot(
    kind="barh"
)

plt.title("Top 15 Cities by EV Charging Stations")
plt.xlabel("Number of Stations")
plt.ylabel("City")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "city_distribution.png")
plt.show()


# ==========================================
# 3. AC VS DC CHARGING POINTS
# ==========================================

charging_counts = df[
    ["ac_points", "dc_points"]
].sum()

plt.figure(figsize=(7, 5))

charging_counts.plot(
    kind="bar"
)

plt.title("Recorded AC vs DC Charging Points")
plt.ylabel("Number of Charging Points")
plt.xlabel("Charging Type")

plt.tight_layout()

plt.savefig(OUTPUT_DIR / "ac_dc_distribution.png")
plt.show()


# ==========================================
# 4. CHARGING POWER DISTRIBUTION
# ==========================================

power_data = df["max_power_kw"].dropna()

plt.figure(figsize=(10, 5))

plt.hist(
    power_data,
    bins=30
)

plt.title("EV Charging Power Distribution")
plt.xlabel("Maximum Power (kW)")
plt.ylabel("Number of Stations")

plt.tight_layout()

plt.savefig(OUTPUT_DIR / "charging_power_distribution.png")
plt.show()


# ==========================================
# 5. CONNECTOR ANALYSIS
# ==========================================

connector_counts = (
    df["connectors"]
    .dropna()
    .value_counts()
    .head(10)
)

print("\nTop Connector Descriptions:")
print(connector_counts)


# ==========================================
# 6. OPERATOR ANALYSIS
# ==========================================

operator_counts = (
    df["operator"]
    .dropna()
    .value_counts()
    .head(10)
)

print("\nTop 10 Operators:")
print(operator_counts)


# ==========================================
# 7. DATA QUALITY
# ==========================================

print("\nMissing Value Percentage:")

print(
    (df.isnull().mean() * 100)
    .sort_values(ascending=False)
    .round(2)
)

print("\n========== EDA COMPLETED ==========")