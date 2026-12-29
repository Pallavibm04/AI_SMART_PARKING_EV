
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[2]

EV_FILE = PROJECT_DIR / "dataset" / "real_world" / "india_ev_charging_station1.csv"

print("=" * 65)
print("INDIA-WIDE EV CHARGING GEOGRAPHICAL ANALYSIS")
print("=" * 65)

df = pd.read_csv(EV_FILE, low_memory=False)

# Clean coordinate columns for analysis
df["lat"] = pd.to_numeric(df["lat"], errors="coerce")
df["lng"] = pd.to_numeric(df["lng"], errors="coerce")

print("\n1. Total EV charging stations:", len(df))

print("\n2. States covered:", df["state_clean"].nunique())
print("\n3. State-wise station distribution:")
print(df["state_clean"].value_counts(dropna=False).to_string())

print("\n4. Top 15 cities:")
print(df["city_clean"].value_counts().head(15).to_string())

print("\n5. Valid geographical coordinates:")
valid_coordinates = df.dropna(subset=["lat", "lng"])
print("Valid:", len(valid_coordinates))
print("Missing:", len(df) - len(valid_coordinates))

print("\n6. Charging connector information:")
print("Available:", df["connectors"].notna().sum())
print("Missing:", df["connectors"].isna().sum())

print("\n7. Charging power information:")
print("Available:", df["max_power_kw"].notna().sum())
print("Missing:", df["max_power_kw"].isna().sum())

print("\n8. Live availability:")
print(df["live_availability_available"].value_counts(dropna=False))

print("\n9. Records included for analysis:")
print(df["analysis_include"].value_counts(dropna=False))

print("\n10. Approximate Pune records:")
print(df["in_pune_bbox_approx"].value_counts(dropna=False))

print("\n" + "=" * 65)
print("INDIA-WIDE EV ANALYSIS COMPLETED")
print("=" * 65)
