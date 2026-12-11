
from pathlib import Path
from datetime import datetime
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_DIR / "automation" / "outputs"
MODEL_OUTPUT_DIR = PROJECT_DIR / "models" / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def generate_alerts():
    alerts = []

    # Read asset risk report
    asset_file = MODEL_OUTPUT_DIR / "asset_risk_report.csv"

    if asset_file.exists():
        assets = pd.read_csv(asset_file)

        for _, asset in assets.iterrows():
            if asset["risk_level"] == "High":
                alerts.append({
                    "timestamp": datetime.now().isoformat(timespec="seconds"),
                    "alert_type": "Asset Risk",
                    "message": f"High-risk asset: {asset['asset_id']} in {asset['region']}",
                    "severity": "High",
                    "owner": "Grid Operations",
                    "status": "Open"
                })

    # Read demand baseline report
    demand_file = MODEL_OUTPUT_DIR / "demand_forecast.csv"

    if demand_file.exists():
        demand = pd.read_csv(demand_file)

        for _, row in demand.iterrows():
            if row["baseline_forecast_kwh"] >= 30:
                alerts.append({
                    "timestamp": datetime.now().isoformat(timespec="seconds"),
                    "alert_type": "Demand Risk",
                    "message": f"High demand baseline in {row['Region']}",
                    "severity": "Medium",
                    "owner": "Grid Operations",
                    "status": "Open"
                })

    # Save alerts
    alert_file = OUTPUT_DIR / "grid_alerts.csv"
    pd.DataFrame(alerts).to_csv(alert_file, index=False)

    print("GridSense Alert Generation")
    print(f"Total alerts generated: {len(alerts)}")

    if alerts:
        for alert in alerts:
            print(
                alert["severity"],
                "-",
                alert["alert_type"],
                "-",
                alert["message"]
            )
    else:
        print("No alerts generated.")

    print("Alert report saved:", alert_file)

if __name__ == "__main__":
    generate_alerts()
