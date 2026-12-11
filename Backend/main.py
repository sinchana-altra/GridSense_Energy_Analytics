
from pathlib import Path

import pandas as pd
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Project directories
PROJECT_DIR = Path(__file__).resolve().parent.parent

ALERTS_FILE = PROJECT_DIR / "automation" / "outputs" / "grid_alerts.csv"
ASSET_RISK_FILE = PROJECT_DIR / "models" / "outputs" / "asset_risk_report.csv"
DEMAND_FILE = PROJECT_DIR / "models" / "outputs" / "demand_forecast.csv"

# Create FastAPI application
app = FastAPI(
    title="GridSense Energy Analytics API",
    description="API for GridSense energy analytics dashboard",
    version="1.0.0"
)

# Allow the React frontend to access the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
        "https://gridsense-energy-analytics.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Helper function to read CSV files
def read_csv_data(file_path: Path):
    if not file_path.exists():
        return []

    try:
        df = pd.read_csv(file_path)
        df = df.astype(object).where(pd.notna(df), None)
        return df.to_dict(orient="records")
    except Exception as error:
        print(f"Error reading {file_path}: {error}")
        return []


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to GridSense Energy Analytics API",
        "status": "running"
    }


# Health check endpoint
@app.get("/health")
def health():
    return {
        "status": "healthy",
        "project": "GridSense"
    }


# Get all alerts
@app.get("/api/alerts")
def get_alerts():
    return read_csv_data(ALERTS_FILE)


# Get asset risk information
@app.get("/api/asset-risk")
def get_asset_risk():
    return read_csv_data(ASSET_RISK_FILE)


# Get demand forecast information
@app.get("/api/demand-forecast")
def get_demand_forecast():
    return read_csv_data(DEMAND_FILE)


# Get project summary
@app.get("/api/summary")
def get_summary():
    alerts = read_csv_data(ALERTS_FILE)
    assets = read_csv_data(ASSET_RISK_FILE)
    demand = read_csv_data(DEMAND_FILE)

    return {
        "project": "GridSense",
        "status": "running",
        "total_alerts": len(alerts),
        "total_assets": len(assets),
        "demand_forecast_records": len(demand)
    }
