
from pathlib import Path
import pandas as pd

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_DIR / "data" / "silver" / "meters_cleaned.csv"
OUTPUT_DIR = PROJECT_DIR / "models" / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def run_demand_analysis():
    print("GridSense Energy Demand Analysis")

    # Load meter readings
    df = pd.read_csv(INPUT_FILE)

    # Convert timestamp
    df["Timestamp"] = pd.to_datetime(
        df["Timestamp"],
        format="%d-%m-%Y %H:%M",
        errors="coerce"
    )

    df["kwh"] = pd.to_numeric(df["kwh"], errors="coerce")
    df = df.dropna(subset=["Timestamp", "kwh"])

    # Calculate hourly demand by region
    hourly = (
        df.groupby(["Timestamp", "Region"], as_index=False)["kwh"]
        .sum()
        .rename(columns={"kwh": "total_demand_kwh"})
    )

    # Save demand analysis
    output_file = OUTPUT_DIR / "hourly_demand.csv"
    hourly.to_csv(output_file, index=False)

    print("\nHourly demand:")
    print(hourly.to_string(index=False))

    # Prototype forecast: latest observed demand as baseline
    latest = hourly.sort_values("Timestamp").groupby("Region").tail(1)
    forecast = latest[["Region", "total_demand_kwh"]].copy()
    forecast = forecast.rename(
        columns={"total_demand_kwh": "baseline_forecast_kwh"}
    )
    forecast["forecast_method"] = "Last observed demand baseline"
    forecast["model_status"] = "Prototype - insufficient historical data"

    forecast_file = OUTPUT_DIR / "demand_forecast.csv"
    forecast.to_csv(forecast_file, index=False)

    print("\nBaseline demand forecast:")
    print(forecast.to_string(index=False))
    print("\nImportant: This is a baseline prototype, not a validated ML forecast.")
    print(f"Results saved in: {OUTPUT_DIR}")

if __name__ == "__main__":
    run_demand_analysis()
