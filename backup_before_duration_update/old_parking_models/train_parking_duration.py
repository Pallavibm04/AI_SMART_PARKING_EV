
import pandas as pd
from pathlib import Path
import joblib

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# ==========================================
# 1. LOAD CLEANED DATASET
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = (
    BASE_DIR / "dataset" / "processed" / "cleaned_parking_ev_dataset.csv"
)

df = pd.read_csv(DATASET_PATH)

print("\n========== DECISION TREE MODEL ==========")
print("\nDataset loaded successfully!")
print("Dataset shape:", df.shape)

# ==========================================
# 2. SELECT INPUT FEATURES AND TARGET
# ==========================================

X = df[
    [
        "vehicle_type",
        "arrival_hour",
        "day_of_week",
        "traffic_density",
        "event_type",
        "event_crowd",
        "parking_occupancy"
    ]
]
y = df["parking_duration"]

# ==========================================
# 3. ENCODE CATEGORICAL FEATURES
# ==========================================

X_encoded = pd.get_dummies(X, drop_first=True, dtype=int)

# ==========================================
# 4. SPLIT TRAINING AND TESTING DATA
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X_encoded,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))

# ==========================================
# 5. CREATE AND TRAIN MODEL
# ==========================================

model = DecisionTreeRegressor(
    max_depth=8,
    random_state=42
)

model.fit(X_train, y_train)

print("\nDecision Tree model trained successfully!")

# ==========================================
# 6. MAKE PREDICTIONS
# ==========================================

y_pred = model.predict(X_test)
# ==========================================
# ACTUAL VS PREDICTED VALUES
# ==========================================

comparison = pd.DataFrame({
    "Actual Duration": y_test.values,
    "Predicted Duration": y_pred.round(2)
})

print("\n========== ACTUAL VS PREDICTED ==========")
print(comparison.head(15))

# ==========================================
# FEATURE IMPORTANCE
# ==========================================

importance = pd.DataFrame({
    "Feature": X_encoded.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\n========== FEATURE IMPORTANCE ==========")
print(importance)

# ==========================================
# 7. EVALUATE MODEL
# ==========================================

mae = mean_absolute_error(y_test, y_pred)
rmse = mean_squared_error(y_test, y_pred) ** 0.5
r2 = r2_score(y_test, y_pred)

print("\n========== MODEL EVALUATION ==========")

print("Mean Absolute Error (MAE):", round(mae, 2))
print("Root Mean Squared Error (RMSE):", round(rmse, 2))
print("R2 Score:", round(r2, 2))

# ==========================================
# 8. SAVE TRAINED MODEL
# ==========================================

MODEL_PATH = BASE_DIR / "models" / "parking_duration_model.pkl"

joblib.dump(
    {
        "model": model,
        "feature_columns": X_encoded.columns.tolist()
    },
    MODEL_PATH
)

print("\nModel saved successfully!")
print("Saved location:", MODEL_PATH)
