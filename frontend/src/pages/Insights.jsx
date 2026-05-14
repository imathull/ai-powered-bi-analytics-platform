import { AlertTriangle, CheckCircle2, CircleDot, Lightbulb, ShieldAlert } from "lucide-react";
import { demoChurnRisk, demoInsights } from "../lib/demoData.js";
import { formatCurrency } from "../lib/format.js";

const severityIcon = {
  positive: CheckCircle2,
  warning: AlertTriangle,
  neutral: CircleDot
};

export default function Insights({ insights = demoInsights, churnRisk = demoChurnRisk }) {
  const insightRows = insights?.length ? insights : demoInsights;
  const churnRows = churnRisk?.length ? churnRisk : demoChurnRisk;

  return (
    <div className="page-stack">
      <div className="page-title-row">
        <div>
          <span className="eyebrow">Smart Analysis</span>
          <h1>AI Insights</h1>
        </div>
      </div>

      <div className="insight-grid">
        {insightRows.map((insight) => {
          const Icon = severityIcon[insight.severity] || Lightbulb;
          return (
            <section className={`insight-card ${insight.severity}`} key={`${insight.title}-${insight.metric}`}>
              <div className="insight-icon">
                <Icon size={20} />
              </div>
              <span>{insight.metric}</span>
              <h2>{insight.title}</h2>
              <p>{insight.body}</p>
              <small>{insight.recommendation}</small>
            </section>
          );
        })}
      </div>

      <section className="table-panel">
        <div className="panel-heading">
          <div>
            <span className="eyebrow">Customer risk</span>
            <h2>Churn Signals</h2>
          </div>
          <ShieldAlert size={22} />
        </div>
        <div className="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Customer</th>
                <th>Last Order</th>
                <th>Orders</th>
                <th>Revenue</th>
                <th>Risk</th>
              </tr>
            </thead>
            <tbody>
              {churnRows.map((customer) => (
                <tr key={customer.customer_name}>
                  <td>{customer.customer_name}</td>
                  <td>{customer.last_order}</td>
                  <td>{customer.orders}</td>
                  <td>{formatCurrency(customer.revenue)}</td>
                  <td>
                    <span className={`risk-badge ${customer.risk_band.toLowerCase()}`}>
                      {customer.risk_band} · {customer.risk_score}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
}

