
import pandas as pd
import folium
from folium.plugins import MarkerCluster

# Load clustered real-world station data
DATA_PATH = "dataset/analysis/dbscan_clustered_stations.csv"

df = pd.read_csv(DATA_PATH)

print("========== EV CHARGING CLUSTER MAP ==========")

# Keep valid coordinates
df = df.dropna(subset=["lat", "lng"]).copy()

print("Total stations:", len(df))
print("Clusters:", df[df["cluster"] != -1]["cluster"].nunique())
print("Noise records:", (df["cluster"] == -1).sum())

# Create India map
india_map = folium.Map(
    location=[22.5, 80.0],
    zoom_start=5,
    tiles="CartoDB positron"
)

# Separate clustered and noise records
clustered = df[df["cluster"] != -1]
noise = df[df["cluster"] == -1]

# Group clustered stations by cluster
for cluster_id, group in clustered.groupby("cluster"):

    # Cluster centre for visualization
    center_lat = group["lat"].mean()
    center_lng = group["lng"].mean()

    folium.CircleMarker(
        location=[center_lat, center_lng],
        radius=5,
        color="blue",
        fill=True,
        fill_opacity=0.7,
        popup=f"Cluster {cluster_id}<br>Station records: {len(group)}"
    ).add_to(india_map)

# Add noise locations using marker clustering
noise_layer = MarkerCluster(name="Noise Locations")

for _, row in noise.iterrows():

    folium.CircleMarker(
        location=[row["lat"], row["lng"]],
        radius=2,
        color="red",
        fill=True,
        fill_opacity=0.5,
        popup=f"Isolated station: {row['name']}"
    ).add_to(noise_layer)

noise_layer.add_to(india_map)

folium.LayerControl().add_to(india_map)

# Save map
output_path = "dataset/analysis/ev_charging_cluster_map.html"

india_map.save(output_path)

print("\nMap saved successfully:", output_path)
