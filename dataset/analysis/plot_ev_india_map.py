
from pathlib import Path
import pandas as pd
import plotly.express as px

# --------------------------------
# 1. Project paths
# --------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "real_world"
    / "india_ev_charging_station1.csv"
)

OUTPUT_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "analysis"
    / "india_ev_charging_map.html"
)

# --------------------------------
# 2. Load dataset
# --------------------------------

df = pd.read_csv(DATA_PATH, low_memory=False)

print("Dataset loaded successfully!")
print(f"Original records: {len(df)}")

# --------------------------------
# 3. Clean geographical coordinates
# --------------------------------

df["lat"] = pd.to_numeric(df["lat"], errors="coerce")
df["lng"] = pd.to_numeric(df["lng"], errors="coerce")

df = df.dropna(subset=["lat", "lng"]).copy()

# Keep coordinates within India's approximate geographical bounds
df = df[
    df["lat"].between(5, 38)
    & df["lng"].between(67, 98)
].copy()

print(f"Valid Indian station coordinates: {len(df)}")

# --------------------------------
# 4. Create interactive geographical map
# --------------------------------

fig = px.scatter_geo(
    df,
    lat="lat",
    lon="lng",
    hover_name="name",
    hover_data={
        "state_clean": True,
        "city_clean": True,
        "max_power_kw": True,
        "lat": False,
        "lng": False
    },
    color="state_clean",
    projection="mercator",
    height=750,
    title="EV Charging Station Distribution Across India"
)

# --------------------------------
# 5. Customize map
# --------------------------------

fig.update_geos(
    lonaxis_range=[67, 98],
    lataxis_range=[5, 38],
    showcountries=True,
    showland=True,
    showcoastlines=True,
    showocean=True,
    showlakes=True,
    showrivers=True,
    landcolor="rgb(235, 235, 235)",
    oceancolor="rgb(220, 235, 245)",
    showframe=False
)

fig.update_traces(
    marker={
        "size": 5,
        "opacity": 0.7
    }
)

fig.update_layout(
    margin={
        "r": 20,
        "t": 70,
        "l": 20,
        "b": 20
    },
    legend_title_text="State / Union Territory"
)

# --------------------------------
# 6. Save interactive map
# --------------------------------

fig.write_html(
    OUTPUT_PATH,
    auto_open=True
)

# --------------------------------
# 7. Display results
# --------------------------------

print("\nIndia EV Charging Station Map Created Successfully!")
print(f"Total stations mapped: {len(df)}")
print(f"Output file: {OUTPUT_PATH}")
