import { ArrowDownRight, ArrowUpRight } from "lucide-react";

export default function KpiCard({ label, value, detail, trend = 0, tone = "teal", icon: Icon }) {
  const TrendIcon = Number(trend) >= 0 ? ArrowUpRight : ArrowDownRight;

  return (
    <section className={`kpi-card tone-${tone}`}>
      <div className="kpi-header">
        <div className="kpi-icon">{Icon ? <Icon size={19} /> : null}</div>
        <span className="trend-pill">
          <TrendIcon size={14} />
          {Math.abs(Number(trend || 0)).toFixed(1)}%
        </span>
      </div>
      <span className="kpi-label">{label}</span>
      <strong>{value}</strong>
      <p>{detail}</p>
    </section>
  );
}

