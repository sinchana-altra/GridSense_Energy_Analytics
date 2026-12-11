
# GridSense – Energy Analytics Platform

## Project Overview

GridSense is an Energy Analytics Platform designed to analyze electricity consumption, monitor grid assets, identify operational risks, forecast demand, and generate alerts.

## Project Objectives

- Analyze electricity consumption patterns.
- Monitor asset and maintenance risks.
- Forecast electricity demand.
- Identify grid operational risks.
- Generate automated alerts.
- Display insights through an interactive React dashboard.

## Technology Stack

| Component | Technology |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Database Queries | SQL |
| Data Visualization | React |
| Frontend | React, Vite |
| Backend | FastAPI |
| API Testing | FastAPI Swagger |
| Workflow Automation | Apache Airflow |
| Testing | Pytest |
| CI Pipeline | GitHub Actions |
| Deployment | Vercel, Render |

## Project Structure

```text
GridSense_project/
├── Backend/
├── Frontend/
├── automation/
├── data/
│   ├── raw_data/
│   └── silver/
├── Documentation/
├── gridsense_dbt/
├── kafka/
├── models/
├── notebooks/
├── python_scripts/
├── Reports/
├── sql/
├── tests/
├── .github/
└── README.md
```

## Main Features

1. Data cleaning and quality validation.
2. Electricity consumption analysis.
3. Peak demand analysis.
4. Asset risk assessment.
5. Demand forecasting prototype.
6. Automated grid alerts.
7. REST API integration.
8. Interactive React dashboard.
9. Automated testing and CI pipeline.

## API Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | API welcome message |
| `/health` | Health check |
| `/api/alerts` | Retrieve alerts |
| `/api/asset-risk` | Retrieve asset risk |
| `/api/demand-forecast` | Retrieve demand forecast |
| `/api/summary` | Project summary |

## Live Deployment

**Frontend:**  
https://gridsense-energy-analytics.vercel.app/

**Backend:**  
https://gridsense-backend-v156.onrender.com

**API Documentation:**  
https://gridsense-backend-v156.onrender.com/docs

## Testing

Run data quality tests:

```bash
python -m pytest tests/test_data_quality.py -v
```

## Running the Backend Locally

```bash
uvicorn Backend.main:app --reload
```

## Running the Frontend Locally

```bash
cd Frontend
npm install
npm run dev
```

## Project Author

Sinchana HR

Electronics and Communication Engineering

## Project Status

Core prototype and deployment completed.
