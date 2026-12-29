import pandas as pd
import joblib

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline

from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor

from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# 1. LOAD DATASET

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = (
    BASE_DIR / "dataset" / "processed"
    / "cleaned_parking_ev_dataset.csv"
)

df = pd.read_csv(DATASET_PATH)

print("\nDataset Loaded Successfully!")
print("Dataset Shape:", df.shape)


# 2. SELECT FEATURES AND TARGET

features = [
    "vehicle_type",
    "arrival_hour",
    "day_of_week",
    "temperature",
    "humidity",
    "rainfall",
    "weather_condition",
    "traffic_density",
    "event_type",
    "event_crowd"
]

X = df[features]
y = df["parking_duration"]

print("\nInput Features:", X.shape)
print("Target Variable:", y.shape)


# 3. IDENTIFY CATEGORICAL AND NUMERICAL FEATURES

categorical_features = [
    "vehicle_type",
    "weather_condition",
    "traffic_density",
    "event_type"
]

numerical_features = [
    "arrival_hour",
    "day_of_week",
    "temperature",
    "humidity",
    "rainfall",
    "event_crowd"
]


# 4. SPLIT DATASET

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Records:", len(X_train))
print("Testing Records:", len(X_test))


# 5. PREPROCESSING

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        ),
        (
            "numerical",
            "passthrough",
            numerical_features
        )
    ]
)


# 6. DEFINE THREE MODELS

models = {
    "Decision Tree": DecisionTreeRegressor(
        max_depth=8,
        random_state=42
    ),

    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        max_depth=12,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=2
    ),

    "XGBoost": XGBRegressor(
        n_estimators=100,
        max_depth=5,
        learning_rate=0.05,
        random_state=42,
        objective="reg:squarederror",
        n_jobs=2
    )
}


# 7. TRAIN AND EVALUATE MODELS

results = []

for name, model in models.items():

    print(f"\nTraining {name}...")

    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("model", model)
    ])

    pipeline.fit(X_train, y_train)

    y_pred = pipeline.predict(X_test)

    mae = mean_absolute_error(y_test, y_pred)
    rmse = mean_squared_error(y_test, y_pred) ** 0.5
    r2 = r2_score(y_test, y_pred)

    results.append({
        "Model": name,
        "MAE": round(mae, 3),
        "RMSE": round(rmse, 3),
        "R2 Score": round(r2, 3)
    })

    # Save the complete pipeline
    filename = name.lower().replace(" ", "_")

    model_path = (
        BASE_DIR / "models"
        / f"parking_duration_{filename}_pipeline.pkl"
    )

    joblib.dump(pipeline, model_path)

    print(f"{name} trained successfully!")
    print("MAE:", round(mae, 3))
    print("RMSE:", round(rmse, 3))
    print("R2 Score:", round(r2, 3))
    print("Model saved:", model_path)


# 8. COMPARE ALL MODELS

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="MAE",
    ascending=True
)

print("\n========== MODEL COMPARISON ==========")
print(results_df.to_string(index=False))


# 9. IDENTIFY BEST MODEL

best_model = results_df.iloc[0]

print("\n========== BEST MODEL ==========")
print("Best Algorithm:", best_model["Model"])
print("MAE:", best_model["MAE"])
print("RMSE:", best_model["RMSE"])
print("R2 Score:", best_model["R2 Score"])


# 10. SAVE COMPARISON RESULTS

results_path = (
    BASE_DIR / "models"
    / "parking_duration_model_comparison.csv"
)

results_df.to_csv(results_path, index=False)

print("\nComparison results saved successfully!")
print("Location:", results_path)