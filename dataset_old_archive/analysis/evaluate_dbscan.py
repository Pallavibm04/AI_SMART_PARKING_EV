
import pandas as pd
import numpy as np

from sklearn.cluster import DBSCAN
from sklearn.metrics import (
    silhouette_score,
    davies_bouldin_score,
    calinski_harabasz_score
)

# =====================================
# LOAD DATASET
# =====================================

DATA_PATH = "dataset/final/final_ev_charging_stations.csv"

df = pd.read_csv(DATA_PATH)

geo = df.dropna(subset=["lat", "lng"]).copy()

locations = geo[["lat", "lng"]].drop_duplicates().copy()

coordinates = np.radians(
    locations[["lat", "lng"]].to_numpy()
)

earth_radius_km = 6371.0088

# =====================================
# EVALUATE DBSCAN CONFIGURATIONS
# =====================================

radii = [5, 10, 15]

results = []

for epsilon_km in radii:

    model = DBSCAN(
        eps=epsilon_km / earth_radius_km,
        min_samples=5,
        metric="haversine",
        algorithm="ball_tree"
    )

    labels = model.fit_predict(coordinates)

    # Exclude noise points for internal cluster metrics
    valid_mask = labels != -1

    valid_coordinates = coordinates[valid_mask]
    valid_labels = labels[valid_mask]

    number_of_clusters = len(set(valid_labels))

    noise_count = int((labels == -1).sum())

    silhouette = np.nan
    davies_bouldin = np.nan
    calinski_harabasz = np.nan

    # Metrics require at least 2 clusters and
    # fewer clusters than evaluated samples
    if (
        number_of_clusters >= 2
        and number_of_clusters < len(valid_labels)
    ):

        # Convert radians to degrees for Euclidean metrics
        # Note: these metrics are approximate for geographic data.
        valid_degrees = np.degrees(valid_coordinates)

        silhouette = silhouette_score(
            valid_degrees,
            valid_labels,
            sample_size=min(5000, len(valid_labels)),
            random_state=42
        )

        davies_bouldin = davies_bouldin_score(
            valid_degrees,
            valid_labels
        )

        calinski_harabasz = calinski_harabasz_score(
            valid_degrees,
            valid_labels
        )

    results.append({
        "Radius_km": epsilon_km,
        "Clusters": number_of_clusters,
        "Noise_locations": noise_count,
        "Noise_percentage": round(
            noise_count / len(locations) * 100, 2
        ),
        "Silhouette_Score": silhouette,
        "Davies_Bouldin_Index": davies_bouldin,
        "Calinski_Harabasz_Score": calinski_harabasz
    })

# =====================================
# DISPLAY AND SAVE RESULTS
# =====================================

comparison = pd.DataFrame(results)

print("\n========== DBSCAN QUALITY EVALUATION ==========")

print(comparison.to_string(index=False))

output_path = (
    "dataset/analysis/dbscan_quality_evaluation.csv"
)

comparison.to_csv(output_path, index=False)

print("\nEvaluation saved:", output_path)
