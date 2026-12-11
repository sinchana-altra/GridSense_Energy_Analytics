
from pathlib import Path
import pandas as pd

# Project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw_data"
SILVER_DIR = PROJECT_DIR / "data" / "silver"

# Create silver folder if it does not exist
SILVER_DIR.mkdir(parents=True, exist_ok=True)

# Six GridSense datasets
datasets = [
    "customers",
    "maintenance",
    "meters",
    "outages",
    "substations",
    "weather"
]

def run_pipeline():
    print("Starting GridSense data pipeline...")

    for dataset in datasets:
        input_file = RAW_DIR / f"{dataset}.csv"

        if not input_file.exists():
            print(f"File not found: {input_file}")
            continue

        # Read the raw CSV file
        df = pd.read_csv(input_file)

        # Remove duplicate rows
        original_rows = len(df)
        df = df.drop_duplicates()

        # Save cleaned data
        output_file = SILVER_DIR / f"{dataset}_cleaned.csv"
        df.to_csv(output_file, index=False)

        print(f"\nDataset: {dataset}")
        print(f"Original rows: {original_rows}")
        print(f"Rows after removing duplicates: {len(df)}")
        print(f"Missing values: {df.isnull().sum().sum()}")
        print(f"Saved to: {output_file}")

    print("\nGridSense data pipeline completed.")

if __name__ == "__main__":
    run_pipeline()
