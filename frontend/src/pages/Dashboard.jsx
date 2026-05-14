import {
  Area,
  AreaChart,
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Line,
  LineChart,
  Pie,
  PieChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis
} from "recharts";
import { BadgeIndianRupee, ReceiptText, TrendingUp, Users } from "lucide-react";
import ChartPanel from "../components/ChartPanel.jsx";
import KpiCard from "../components/KpiCard.jsx";
import { demoForecast, demoSummary } from "../lib/demoData.js";
import { formatCurrency, formatNumber, formatPercent } from "../lib/format.js";

const chartColors = ["#0f766e", "#4338ca", "#b45309", "#be123c", "#0f172a", "#15803d"];

export default function Dashboard({ summary = demoSummary, forecast = demoForecast, loading }) {
  const kpis = summary?.kpis || demoSummary.kpis;
  const monthly = summary?.monthly_revenue?.length ? summary.monthly_revenue : demoSummary.monthly_revenue;
  const categories = summary?.category_performance?.length
    ? summary.category_performance
    : demoSummary.category_performance;
  const regions = summary?.region_performance?.length ? summary.region_performance : demoSummary.region_performance;
  const forecastRows = forecast?.forecast?.length ? forecast.forecast : demoForecast.forecast;

  return (
    <div className="page-stack">
      <div className="page-title-row">
        <div>
          <span className="eyebrow">Executive Dashboard</span>
          <h1>Business Intelligence Overview</h1>
        </div>
        <span className={`status-chip ${loading ? "loading" : ""}`}>{loading ? "Syncing" : "Live data"}</span>
      </div>

      <div className="kpi-grid">
        <KpiCard
          detail={`${formatPercent(kpis.monthly_growth)} vs previous month`}
          icon={BadgeIndianRupee}
          label="Total Revenue"
          tone="teal"
          trend={kpis.monthly_growth}
          value={formatCurrency(kpis.total_revenue)}
        />
        <KpiCard
          detail={`${formatPercent(kpis.profit_margin)} profit margin`}
          icon={TrendingUp}
          label="Total Profit"
          tone="indigo"
          trend={kpis.profit_margin}
          value={formatCurrency(kpis.total_profit)}
        />
        <KpiCard
          detail={`${formatCurrency(kpis.average_order_value)} average order`}
          icon={ReceiptText}
          label="Orders"
          tone="amber"
          trend={kpis.monthly_growth}
          value={formatNumber(kpis.total_orders)}
        />
        <KpiCard
          detail={`${formatNumber(kpis.anomalies)} anomalies flagged`}
          icon={Users}
          label="Active Customers"
          tone="rose"
          trend={kpis.anomalies ? -1 : 1}
          value={formatNumber(kpis.active_customers)}
        />
      </div>

      <div className="dashboard-grid">
        <ChartPanel eyebrow="Revenue and profit" title="Monthly Trend">
          <ResponsiveContainer width="100%" height={300}>
            <AreaChart data={monthly}>
              <defs>
                <linearGradient id="revenueFill" x1="0" x2="0" y1="0" y2="1">
                  <stop offset="5%" stopColor="#0f766e" stopOpacity={0.32} />
                  <stop offset="95%" stopColor="#0f766e" stopOpacity={0.02} />
                </linearGradient>
              </defs>
              <CartesianGrid stroke="#e5e7eb" vertical={false} />
              <XAxis dataKey="month" minTickGap={18} tick={{ fontSize: 12 }} />
              <YAxis tick={{ fontSize: 12 }} width={72} />
              <Tooltip formatter={(value) => formatCurrency(value)} />
              <Area dataKey="revenue" fill="url(#revenueFill)" stroke="#0f766e" strokeWidth={2} type="monotone" />
              <Line dataKey="profit" dot={false} stroke="#4338ca" strokeWidth={2} type="monotone" />
            </AreaChart>
          </ResponsiveContainer>
        </ChartPanel>

        <ChartPanel eyebrow="Linear regression" title="Sales Forecast">
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={forecastRows}>
              <CartesianGrid stroke="#e5e7eb" vertical={false} />
              <XAxis dataKey="month" tick={{ fontSize: 12 }} />
              <YAxis tick={{ fontSize: 12 }} width={72} />
              <Tooltip formatter={(value) => formatCurrency(value)} />
              <Line
                dataKey="predicted_revenue"
                dot={{ r: 4 }}
                stroke="#b45309"
                strokeWidth={3}
                type="monotone"
              />
            </LineChart>
          </ResponsiveContainer>
        </ChartPanel>

        <ChartPanel eyebrow="Product mix" title="Category Revenue">
          <ResponsiveContainer width="100%" height={285}>
            <PieChart>
              <Pie data={categories} dataKey="revenue" innerRadius={68} outerRadius={104} paddingAngle={2}>
                {categories.map((entry, index) => (
                  <Cell fill={chartColors[index % chartColors.length]} key={entry.category} />
                ))}
              </Pie>
              <Tooltip formatter={(value) => formatCurrency(value)} />
            </PieChart>
          </ResponsiveContainer>
          <div className="legend-list">
            {categories.map((item, index) => (
              <span key={item.category}>
                <i style={{ background: chartColors[index % chartColors.length] }} />
                {item.category}
              </span>
            ))}
          </div>
        </ChartPanel>

        <ChartPanel eyebrow="Regional performance" title="Revenue by Region">
          <ResponsiveContainer width="100%" height={330}>
            <BarChart data={regions} layout="vertical" margin={{ left: 12, right: 18 }}>
              <CartesianGrid stroke="#e5e7eb" horizontal={false} />
              <XAxis tick={{ fontSize: 12 }} type="number" />
              <YAxis dataKey="region" tick={{ fontSize: 12 }} type="category" width={96} />
              <Tooltip formatter={(value) => formatCurrency(value)} />
              <Bar dataKey="revenue" fill="#4338ca" radius={[0, 5, 5, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </ChartPanel>
      </div>
    </div>
  );
}

