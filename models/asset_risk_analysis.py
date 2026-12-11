
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "silver"
OUTPUT_DIR = PROJECT_DIR / "models" / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def run_asset_risk_analysis():
    assets = pd.read_csv(DATA_DIR / "substations_cleaned.csv")
    maintenance = pd.read_csv(DATA_DIR / "maintenance_cleaned.csv")

    # Standardize column names
    assets.columns = assets.columns.str.strip().str.lower()
    maintenance.columns = maintenance.columns.str.strip().str.lower()

    # Rename status columns to avoid conflicts
    assets = assets.rename(columns={"status": "asset_status"})
    maintenance = maintenance.rename(
        columns={"status": "maintenance_status"}
    )

    # Match maintenance records to assets
    result = assets.merge(
        maintenance,
        on="asset_id",
        how="left"
    )

    def calculate_risk(row):
        score = 0

        if str(row["asset_status"]).strip().lower() == "inactive":
            score += 70

        if str(row.get("maintenance_status", "")).strip().lower() in [
            "pending", "in progress"
        ]:
            score += 30

        return min(score, 100)

    result["risk_score"] = result.apply(calculate_risk, axis=1)

    result["risk_level"] = result["risk_score"].apply(
        lambda score: "High" if score >= 70
        else "Medium" if score >= 30
        else "Low"
    )

    output_file = OUTPUT_DIR / "asset_risk_report.csv"
    result.to_csv(output_file, index=False)

    print("\nGridSense Asset Risk Analysis")
    print(result[
        ["asset_id", "region", "asset_status",
         "maintenance_status", "risk_score", "risk_level"]
    ].to_string(index=False))

    print("\nReport saved:", output_file)
    print("\nNote: This is a rule-based prototype, not a trained ML model.")

if __name__ == "__main__":
    run_asset_risk_analysis()
