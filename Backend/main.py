
from pathlib import Path

import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware


# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent

ALERTS_FILE = (
    PROJECT_DIR / "automation" / "outputs" / "grid_alerts.csv"
)

RISK_FILE = (
    PROJECT_DIR / "models" / "outputs" / "asset_risk_report.csv"
)

DEMAND_FILE = (
    PROJECT_DIR / "models" / "outputs" / "demand_forecast.csv"
)


# Create FastAPI application
app = FastAPI(
    title="GridSense Energy Analytics API",
    description="API for energy demand, asset risk and grid alerts",
    version="1.0.0"
)


# Allow React frontend to communicate with API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def read_csv_file(file_path):
    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail=f"Data file not found: {file_path.name}"
        )

    try:
        df = pd.read_csv(file_path)
        return df.fillna("").to_dict(orient="records")
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to read {file_path.name}: {str(error)}"
        )


@app.get("/")
def home():
    return {
        "message": "Welcome to GridSense Energy Analytics API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "GridSense"
    }


@app.get("/api/alerts")
def get_alerts():
    return read_csv_file(ALERTS_FILE)


@app.get("/api/asset-risk")
def get_asset_risk():
    return read_csv_file(RISK_FILE)


@app.get("/api/demand-forecast")
def get_demand_forecast():
    return read_csv_file(DEMAND_FILE)


@app.get("/api/summary")
def get_summary():
    alerts = read_csv_file(ALERTS_FILE)
    risks = read_csv_file(RISK_FILE)
    demand = read_csv_file(DEMAND_FILE)

    return {
        "total_alerts": len(alerts),
        "total_assets": len(risks),
        "total_forecast_records": len(demand),
        "high_risk_assets": sum(
            1 for item in risks
            if str(item.get("risk_level", "")).lower() == "high"
        )
    }
