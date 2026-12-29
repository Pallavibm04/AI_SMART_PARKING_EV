
import pandas as pd
from pathlib import Path
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. Load dataset

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = (
    BASE_DIR / "dataset" / "processed" / "cleaned_parking_ev_dataset.csv"
)

df = pd.read_csv(DATASET_PATH)

print("\n========== RANDOM FOREST MODEL ==========")
print("Dataset loaded:", df.shape)

# 2. Select features and target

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

# 3. Encode categorical features

X_encoded = pd.get_dummies(X, drop_first=True, dtype=int)

# 4. Split dataset

X_train, X_test, y_train, y_test = train_test_split(
    X_encoded,
    y,
    test_size=0.2,
    random_state=42
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# 5. Create and train Random Forest

model = RandomForestRegressor(
    n_estimators=200,
    max_depth=12,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

print("\nRandom Forest trained successfully!")

# 6. Make predictions

y_pred = model.predict(X_test)

# 7. Evaluate model

mae = mean_absolute_error(y_test, y_pred)
rmse = mean_squared_error(y_test, y_pred) ** 0.5
r2 = r2_score(y_test, y_pred)

print("\n========== MODEL EVALUATION ==========")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 2))

# 8. Save model

MODEL_PATH = BASE_DIR / "models" / "parking_duration_rf_model.pkl"

joblib.dump(
    {
        "model": model,
        "feature_columns": X_encoded.columns.tolist()
    },
    MODEL_PATH
)

print("\nRandom Forest model saved successfully!")
print("Saved location:", MODEL_PATH)
