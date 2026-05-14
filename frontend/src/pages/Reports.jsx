import { CloudSun, Download, FileSpreadsheet, FileText, RefreshCw } from "lucide-react";
import { useEffect, useState } from "react";
import { downloadReport, getCurrency, getWeather } from "../lib/api.js";

export default function Reports({ token }) {
  const [currency, setCurrency] = useState(null);
  const [weather, setWeather] = useState(null);
  const [status, setStatus] = useState("");

  async function loadExternalSignals() {
    try {
      const [currencyPayload, weatherPayload] = await Promise.all([getCurrency(token), getWeather(token)]);
      setCurrency(currencyPayload);
      setWeather(weatherPayload);
    } catch {
      setCurrency(null);
      setWeather(null);
    }
  }

  useEffect(() => {
    loadExternalSignals();
  }, []);

  async function handleDownload(kind) {
    setStatus("");
    try {
      await downloadReport(token, kind);
      setStatus(kind === "pdf" ? "PDF report generated." : "Excel export generated.");
    } catch (err) {
      setStatus(err.message);
    }
  }

  return (
    <div className="page-stack">
      <div className="page-title-row">
        <div>
          <span className="eyebrow">Reporting</span>
          <h1>Reports and Integrations</h1>
        </div>
        <button className="secondary-button compact" onClick={loadExternalSignals} type="button">
          <RefreshCw size={16} />
          Refresh
        </button>
      </div>

      <div className="report-grid">
        <section className="action-panel">
          <FileText size={30} />
          <h2>Executive PDF</h2>
          <p>KPIs, forecast, and insight summary.</p>
          <button className="primary-button" onClick={() => handleDownload("pdf")} type="button">
            <Download size={17} />
            Generate PDF
          </button>
        </section>
        <section className="action-panel">
          <FileSpreadsheet size={30} />
          <h2>Excel Workbook</h2>
          <p>Cleaned rows, KPI tables, trends, and forecast.</p>
          <button className="secondary-button" onClick={() => handleDownload("excel")} type="button">
            <Download size={17} />
            Export Excel
          </button>
        </section>
        <section className="action-panel">
          <CloudSun size={30} />
          <h2>External Signals</h2>
          <div className="signal-list">
            <span>USD to INR: {currency?.rates?.INR ? currency.rates.INR.toFixed(2) : "n/a"}</span>
            <span>Kerala temp: {weather?.temperature ?? "n/a"}°C</span>
            <span>Source: {weather?.source || currency?.source || "n/a"}</span>
          </div>
        </section>
      </div>

      {status ? <p className="success-banner">{status}</p> : null}

      <section className="table-panel">
        <div className="panel-heading">
          <div>
            <span className="eyebrow">Power BI</span>
            <h2>Dashboard Handoff</h2>
          </div>
        </div>
        <div className="handoff-grid">
          <span>PostgreSQL tables</span>
          <strong>users · datasets · sales_records</strong>
          <span>SQL assets</span>
          <strong>powerbi/sales_analytics_queries.sql</strong>
          <span>DAX measures</span>
          <strong>Total Revenue · Total Profit · Profit Margin · AOV</strong>
        </div>
      </section>
    </div>
  );
}

