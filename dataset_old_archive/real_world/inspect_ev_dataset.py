import pandas as pd

# Load the real-world EV charging dataset
file_path = "dataset/real_world/india_ev_charging_stations.csv"

df = pd.read_csv(file_path)

# Display dataset information
print("\n========== DATASET INFORMATION ==========")

print("\nTotal Rows and Columns:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nDataset Information:")
df.info()