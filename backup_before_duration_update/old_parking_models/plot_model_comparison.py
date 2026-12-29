import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load comparison results
file_path = BASE_DIR / "models" / "parking_duration_model_comparison.csv"
df = pd.read_csv(file_path)

print("Model comparison data loaded!")
print(df)

# Create output folder
output_dir = BASE_DIR / "models" / "graphs"
output_dir.mkdir(exist_ok=True)

# 1. MAE Comparison
plt.figure(figsize=(8, 5))
plt.bar(df["Model"], df["MAE"])
plt.title("MAE Comparison")
plt.xlabel("Machine Learning Models")
plt.ylabel("Mean Absolute Error")
plt.tight_layout()
plt.savefig(output_dir / "mae_comparison.png")
plt.show()

# 2. RMSE Comparison
plt.figure(figsize=(8, 5))
plt.bar(df["Model"], df["RMSE"])
plt.title("RMSE Comparison")
plt.xlabel("Machine Learning Models")
plt.ylabel("Root Mean Squared Error")
plt.tight_layout()
plt.savefig(output_dir / "rmse_comparison.png")
plt.show()

# 3. R2 Score Comparison
plt.figure(figsize=(8, 5))
plt.bar(df["Model"], df["R2 Score"])
plt.title("R2 Score Comparison")
plt.xlabel("Machine Learning Models")
plt.ylabel("R2 Score")
plt.tight_layout()
plt.savefig(output_dir / "r2_comparison.png")
plt.show()

print("\nAll graphs generated successfully!")
print("Graphs saved in:", output_dir)