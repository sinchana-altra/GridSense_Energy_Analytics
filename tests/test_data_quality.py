
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
SILVER_DIR = PROJECT_DIR / "data" / "silver"

DATASETS = [
    "customers",
    "maintenance",
    "meters",
    "outages",
    "substations",
    "weather"
]

def test_all_cleaned_files_exist():
    for name in DATASETS:
        file_path = SILVER_DIR / f"{name}_cleaned.csv"
        assert file_path.exists(), f"Missing file: {file_path.name}"

def test_datasets_are_not_empty():
    for name in DATASETS:
        file_path = SILVER_DIR / f"{name}_cleaned.csv"
        df = pd.read_csv(file_path)
        assert not df.empty, f"{name} dataset is empty"

def test_no_duplicate_rows():
    for name in DATASETS:
        file_path = SILVER_DIR / f"{name}_cleaned.csv"
        df = pd.read_csv(file_path)
        assert not df.duplicated().any(), f"Duplicates found in {name}"

def test_no_fully_empty_rows():
    for name in DATASETS:
        file_path = SILVER_DIR / f"{name}_cleaned.csv"
        df = pd.read_csv(file_path)
        assert not df.isnull().all(axis=1).any(), (
            f"Fully empty row found in {name}"
        )
