
import pandas as pd
import numpy as np
from sklearn.cluster import DBSCAN

# Load the real-world dataset
DATA_PATH = "dataset/final/final_ev_charging_stations.csv"

df = pd.read_csv(DATA_PATH)

# Keep records with valid coordinates
geo = df.dropna(subset=["lat", "lng"]).copy()

# Use unique coordinate pairs
locations = geo[["lat", "lng"]].drop_duplicates().copy()

coordinates = np.radians(
    locations[["lat", "lng"]].to_numpy()
)

earth_radius_km = 6371.0088
min_samples = 5

radii_km = [5, 10, 15]

results = []

print("========== DBSCAN PARAMETER COMPARISON ==========")
print("Original station records:", len(df))
print("Unique coordinate locations:", len(locations))

for radius in radii_km:

    model = DBSCAN(
        eps=radius / earth_radius_km,
        min_samples=min_samples,
        metric="haversine",
        algorithm="ball_tree"
    )

    labels = model.fit_predict(coordinates)

    cluster_count = len(set(labels) - {-1})
    noise_count = int((labels == -1).sum())
    noise_percentage = (noise_count / len(locations)) * 100

    results.append({
        "Radius_km": radius,
        "Min_samples": min_samples,
        "Clusters": cluster_count,
        "Noise_locations": noise_count,
        "Noise_percentage": round(noise_percentage, 2)
    })

    print("\nRadius:", radius, "km")
    print("Clusters:", cluster_count)
    print("Noise locations:", noise_count)
    print("Noise percentage:", round(noise_percentage, 2), "%")

# Save comparison results
report = pd.DataFrame(results)

output_path = "dataset/analysis/dbscan_parameter_comparison.csv"
report.to_csv(output_path, index=False)

print("\n========== COMPARISON SUMMARY ==========")
print(report.to_string(index=False))
print("\nSaved report:", output_path)
