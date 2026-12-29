import pandas as pd
import joblib
import matplotlib.pyplot as plt

from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load trained Random Forest pipeline
MODEL_PATH = (
    BASE_DIR / "models"
    / "parking_duration_random_forest_pipeline.pkl"
)

pipeline = joblib.load(MODEL_PATH)

print("Random Forest model loaded successfully!")

# Extract trained model
model = pipeline.named_steps["model"]

# Get feature names after preprocessing
preprocessor = pipeline.named_steps["preprocessor"]
feature_names = preprocessor.get_feature_names_out()

# Get feature importance values
importance = model.feature_importances_

# Create DataFrame
importance_df = pd.DataFrame({
    "Feature": feature_names,
    "Importance": importance
})

# Sort by importance
importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)

print("\n========== FEATURE IMPORTANCE ==========")
print(importance_df.to_string(index=False))

# Save results
OUTPUT_PATH = (
    BASE_DIR / "models"
    / "parking_feature_importance.csv"
)

importance_df.to_csv(OUTPUT_PATH, index=False)

# Plot graph
plt.figure(figsize=(10, 7))

plt.barh(
    importance_df["Feature"],
    importance_df["Importance"]
)

plt.xlabel("Importance Score")
plt.ylabel("Features")
plt.title("Random Forest - Parking Duration Feature Importance")

plt.gca().invert_yaxis()
plt.tight_layout()

# Save graph
GRAPH_PATH = (
    BASE_DIR / "models"
    / "parking_feature_importance.png"
)

plt.savefig(GRAPH_PATH)
plt.show()

print("\nFeature importance analysis completed!")
print("CSV saved:", OUTPUT_PATH)
print("Graph saved:", GRAPH_PATH)