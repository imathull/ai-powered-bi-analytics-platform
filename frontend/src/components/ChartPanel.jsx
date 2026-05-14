export default function ChartPanel({ title, eyebrow, action, children }) {
  return (
    <section className="chart-panel">
      <div className="panel-heading">
        <div>
          {eyebrow ? <span className="eyebrow">{eyebrow}</span> : null}
          <h2>{title}</h2>
        </div>
        {action}
      </div>
      <div className="chart-frame">{children}</div>
    </section>
  );
}

