
from pathlib import Path
import pandas as pd
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[2]

PARKING_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "parking"
    / "parking_finall.csv"
)

EV_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "final"
    / "pune_ev_charging_stations.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "dataset" / "final"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_PATH = OUTPUT_DIR / "parking_ev_proximity.csv"

# Load datasets
parking = pd.read_csv(PARKING_PATH)
ev = pd.read_csv(EV_PATH, low_memory=False)

# Convert coordinates to numeric
parking["latitude_approx"] = pd.to_numeric(
    parking["latitude_approx"], errors="coerce"
)
parking["longitude_approx"] = pd.to_numeric(
    parking["longitude_approx"], errors="coerce"
)

ev["lat"] = pd.to_numeric(ev["lat"], errors="coerce")
ev["lng"] = pd.to_numeric(ev["lng"], errors="coerce")

# Keep records with valid coordinates
parking = parking.dropna(
    subset=["latitude_approx", "longitude_approx"]
).copy()

ev = ev.dropna(subset=["lat", "lng"]).copy()

# Haversine distance calculation
def haversine(lat1, lon1, lat2, lon2):
    earth_radius_km = 6371.0

    lat1 = np.radians(lat1)
    lon1 = np.radians(lon1)
    lat2 = np.radians(lat2)
    lon2 = np.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        np.sin(dlat / 2) ** 2
        + np.cos(lat1)
        * np.cos(lat2)
        * np.sin(dlon / 2) ** 2
    )

    return 2 * earth_radius_km * np.arcsin(
        np.sqrt(np.clip(a, 0, 1))
    )


results = []

# Calculate distance from every parking location
# to every EV charging station
for _, p in parking.iterrows():

    distances = haversine(
        p["latitude_approx"],
        p["longitude_approx"],
        ev["lat"].to_numpy(),
        ev["lng"].to_numpy()
    )

    for index, distance in zip(ev.index, distances):

        station = ev.loc[index]

        results.append({
            "parking_id": p["parking_id"],
            "parking_location": p["location"],
            "parking_latitude": p["latitude_approx"],
            "parking_longitude": p["longitude_approx"],
            "ev_station_name": station["name"],
            "ev_operator": station["operator"],
            "ev_city": station["city_clean"],
            "ev_latitude": station["lat"],
            "ev_longitude": station["lng"],
            "distance_km": round(float(distance), 3),
            "max_power_kw": station["max_power_kw"],
            "connector_types": station["connector_types"],
            "point_validation_status": station[
                "point_validation_status"
            ]
        })

proximity_df = pd.DataFrame(results)

# Sort by parking location and distance
proximity_df = proximity_df.sort_values(
    ["parking_id", "distance_km"]
)

proximity_df.to_csv(OUTPUT_PATH, index=False)

print("\nPARKING–EV GEOGRAPHICAL INTEGRATION COMPLETED")
print("=" * 55)

print("Parking locations:", len(parking))
print("EV charging stations:", len(ev))
print("Distance combinations:", len(proximity_df))

print("\nOUTPUT FILE:")
print(OUTPUT_PATH)

print("\nNEAREST EV STATION FOR EACH PARKING LOCATION:")

nearest = proximity_df.groupby(
    "parking_id", sort=False
).first().reset_index()

print(
    nearest[
        [
            "parking_id",
            "parking_location",
            "ev_station_name",
            "distance_km"
        ]
    ].to_string(index=False)
)

print("\nFIRST 10 PROXIMITY RECORDS:")
print(
    proximity_df.head(10)[
        [
            "parking_location",
            "ev_station_name",
            "distance_km"
        ]
    ].to_string(index=False)
)
