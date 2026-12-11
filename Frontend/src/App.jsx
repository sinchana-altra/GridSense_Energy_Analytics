
import { useEffect, useState } from "react";
import "./App.css";

const API = "https://gridsense-backend-v156.onrender.com";

function DataTable({ title, data }) {
  if (!data || data.length === 0) {
    return (
      <section className="panel">
        <h2>{title}</h2>
        <p>No records available.</p>
      </section>
    );
  }

  const columns = Object.keys(data[0]);

  return (
    <section className="panel">
      <h2>{title}</h2>
      <div className="table-container">
        <table>
          <thead>
            <tr>
              {columns.map((column) => (
                <th key={column}>{column.replaceAll("_", " ")}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {data.map((item, index) => (
              <tr key={index}>
                {columns.map((column) => (
                  <td key={column}>{String(item[column] ?? "-")}</td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}

function App() {
  const [summary, setSummary] = useState(null);
  const [alerts, setAlerts] = useState([]);
  const [risks, setRisks] = useState([]);
  const [demand, setDemand] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadDashboard() {
      try {
        setLoading(true);
        setError("");

        const [summaryRes, alertsRes, risksRes, demandRes] =
          await Promise.all([
            fetch(`${API}/api/summary`),
            fetch(`${API}/api/alerts`),
            fetch(`${API}/api/asset-risk`),
            fetch(`${API}/api/demand-forecast`),
          ]);

        if (
          !summaryRes.ok ||
          !alertsRes.ok ||
          !risksRes.ok ||
          !demandRes.ok
        ) {
          throw new Error("Unable to load dashboard data from API.");
        }

        setSummary(await summaryRes.json());
        setAlerts(await alertsRes.json());
        setRisks(await risksRes.json());
        setDemand(await demandRes.json());
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    loadDashboard();
  }, []);

  if (loading) {
    return <div className="loading">Loading GridSense Dashboard...</div>;
  }

  return (
    <main className="dashboard">
      <header className="header">
        <div>
          <p className="eyebrow">ENERGY ANALYTICS PLATFORM</p>
          <h1>GridSense</h1>
          <p>Smart Grid Monitoring and Analytics Dashboard</p>
        </div>

        <div className="live-status">
          <span className="status-dot"></span>
          API Connected
        </div>
      </header>

      {error && <div className="error">{error}</div>}

      <section className="welcome">
        <h2>Grid Operations Overview</h2>
        <p>
          Monitor energy demand, asset health and operational alerts
          from one dashboard.
        </p>
      </section>

      <section className="cards">
        <div className="stat-card">
          <p>Total Alerts</p>
          <h2>{summary?.total_alerts ?? 0}</h2>
        </div>

        <div className="stat-card">
          <p>Total Assets</p>
          <h2>{summary?.total_assets ?? 0}</h2>
        </div>

        <div className="stat-card">
          <p>High Risk Assets</p>
          <h2>{summary?.high_risk_assets ?? 0}</h2>
        </div>

        <div className="stat-card">
          <p>Forecast Records</p>
          <h2>{summary?.total_forecast_records ?? 0}</h2>
        </div>
      </section>

      <DataTable title="Grid Alerts" data={alerts} />
      <DataTable title="Asset Risk Analysis" data={risks} />
      <DataTable title="Energy Demand Forecast" data={demand} />

      <footer>
        GridSense Energy Analytics | React + FastAPI
      </footer>
    </main>
  );
}

export default App;
