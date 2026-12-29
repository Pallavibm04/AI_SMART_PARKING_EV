
import pandas as pd

input_path = "dataset/analysis/dbscan_clustered_stations.csv"
output_path = "dataset/analysis/cluster_distribution_summary.csv"

df = pd.read_csv(input_path)

print("========== CLUSTER DISTRIBUTION ANALYSIS ==========")

# Exclude noise locations
clustered = df[df["cluster"] != -1].copy()

# Count unique coordinate pairs and original station records
summary = (
    clustered.groupby("cluster")
    .agg(
        unique_locations=("lat", lambda x: x.groupby(clustered.loc[x.index, "lng"]).ngroups),
        station_records=("name", "count")
    )
    .reset_index()
)

# Calculate percentage of all original station records
summary["station_percentage"] = (
    summary["station_records"] / len(df) * 100
).round(2)

print("\nTotal clusters:", len(summary))
print("\nCluster size statistics:")
print(summary[["unique_locations", "station_records"]].describe().to_string())

print("\nLargest 15 clusters:")
print(
    summary.sort_values(
        "station_records", ascending=False
    ).head(15).to_string(index=False)
)

print("\nSmallest 15 clusters:")
print(
    summary.sort_values(
        "station_records", ascending=True
    ).head(15).to_string(index=False)
)

# Save summary
summary.to_csv(output_path, index=False)

print("\nSaved cluster summary:", output_path)
