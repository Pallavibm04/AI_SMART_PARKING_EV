
import pandas as pd
import numpy as np
from sklearn.cluster import DBSCAN
from pathlib import Path

# =====================================
# LOAD DATASET
# =====================================

DATA_PATH = "dataset/final/final_ev_charging_stations.csv"

df = pd.read_csv(DATA_PATH)

# Keep valid geographical coordinates
geo = df.dropna(subset=["lat", "lng"]).copy()

# Use unique coordinate pairs for clustering
locations = (
    geo.groupby(["lat", "lng"])
    .size()
    .reset_index(name="station_records_at_location")
)

print("Original station records:", len(df))
print("Unique coordinate locations:", len(locations))# =====================================
# DBSCAN CLUSTERING
# =====================================

coordinates = np.radians(
    locations[["lat", "lng"]].to_numpy()
)

# Approximate 5 km neighbourhood radius
earth_radius_km = 6371.0088
epsilon_km = 5

dbscan = DBSCAN(
    eps=epsilon_km / earth_radius_km,
    min_samples=5,
    metric="haversine",
    algorithm="ball_tree"
)

locations["cluster"] = dbscan.fit_predict(coordinates)

# =====================================
# RESULTS
# =====================================

cluster_count = len(
    set(locations["cluster"]) - {-1}
)

noise_count = (locations["cluster"] == -1).sum()

print("\n========== DBSCAN RESULTS ==========")
print("Clusters identified:", cluster_count)
print("Noise locations:", noise_count)

print("\nLocations per cluster:")
print(
    locations["cluster"]
    .value_counts()
    .sort_index()
)

# =====================================
# MAP CLUSTERS BACK TO STATION RECORDS
# =====================================

df = df.merge(
    locations,
    on=["lat", "lng"],
    how="left"
)

# =====================================
# SAVE RESULTS
# =====================================

output_path = Path(
    "dataset/analysis/dbscan_clustered_stations.csv"
)

output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("\nClustered station records:", len(df))
print("Saved:", output_path)
