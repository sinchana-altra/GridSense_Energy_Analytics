
import pandas as pd
import os

# Folder containing the six CSV files
data_path = os.path.join(os.path.dirname(__file__), "data", "raw_data")

# List of datasets
datasets = {
    "Meters": "meters.csv",
    "Substations": "substations.csv",
    "Outages": "outages.csv",
    "Weather": "weather.csv",
    "Customers": "customers.csv",
    "Maintenance": "maintenance.csv"
}

# Load all datasets
for name, file in datasets.items():
    file_path = os.path.join(data_path, file)
    df = pd.read_csv(file_path)
    print("File:", file_path)
    # Standardize column names
df.columns = df.columns.str.strip().str.lower()

# Remove temporary duplicate-check column
if "record_key" in df.columns:
    df = df.drop(columns=["record_key"])
    print("Columns:", df.columns.tolist())
    if file_path.endswith("meters.csv"):
      df["timestamp"] = pd.to_datetime(df["timestamp"])
    print("Timestamp data type:", df["timestamp"].dtype)

    print(f"\n{name} Dataset")
    print("Shape:", df.shape)
    print(df.head())
    print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)
