export const demoSummary = {
  kpis: {
    total_revenue: 10597719,
    total_profit: 3700019,
    profit_margin: 34.91,
    total_orders: 44,
    average_order_value: 240857,
    active_customers: 33,
    monthly_growth: -8.76,
    anomalies: 0
  },
  monthly_revenue: [
    { month: "2025-01", revenue: 462000, profit: 161200, orders: 3 },
    { month: "2025-02", revenue: 686590, profit: 244790, orders: 3 },
    { month: "2025-03", revenue: 367212, profit: 137212, orders: 3 },
    { month: "2025-04", revenue: 713300, profit: 280300, orders: 3 },
    { month: "2025-05", revenue: 536252, profit: 263052, orders: 3 },
    { month: "2025-06", revenue: 826108, profit: 299108, orders: 3 },
    { month: "2025-07", revenue: 701081, profit: 258081, orders: 3 },
    { month: "2025-08", revenue: 1195153, profit: 502153, orders: 3 },
    { month: "2025-09", revenue: 520488, profit: 293488, orders: 3 },
    { month: "2025-10", revenue: 888610, profit: 306110, orders: 3 },
    { month: "2025-11", revenue: 1193619, profit: 325619, orders: 3 },
    { month: "2025-12", revenue: 1230196, profit: 373196, orders: 3 },
    { month: "2026-01", revenue: 447200, profit: 268200, orders: 2 },
    { month: "2026-02", revenue: 814100, profit: 264100, orders: 2 },
    { month: "2026-03", revenue: 660660, profit: 365660, orders: 2 },
    { month: "2026-04", revenue: 747701, profit: 399701, orders: 2 }
  ],
  category_performance: [
    { category: "Software", revenue: 4796766, profit: 2571766, orders: 16 },
    { category: "Electronics", revenue: 3801202, profit: 1310202, orders: 14 },
    { category: "Hardware", revenue: 1999751, profit: 803251, orders: 14 }
  ],
  region_performance: [
    { region: "Kerala", revenue: 3586741, profit: 1616741, customers: 9 },
    { region: "Karnataka", revenue: 1295015, profit: 606015, customers: 5 },
    { region: "Maharashtra", revenue: 1456724, profit: 616724, customers: 5 },
    { region: "Tamil Nadu", revenue: 1285292, profit: 484792, customers: 5 },
    { region: "Delhi", revenue: 1180179, profit: 481179, customers: 4 },
    { region: "Goa", revenue: 988775, profit: 324775, customers: 4 }
  ],
  top_customers: [
    { customer_name: "Nova Labs", revenue: 984096, profit: 325096, orders: 2 },
    { customer_name: "Metro Foods", revenue: 721660, profit: 325660, orders: 3 },
    { customer_name: "Northstar Clinic", revenue: 637470, profit: 377470, orders: 2 },
    { customer_name: "Asha Retail", revenue: 504432, profit: 230432, orders: 3 }
  ]
};

export const demoForecast = {
  model: "linear_regression",
  confidence: "medium",
  slope: 24132,
  history: demoSummary.monthly_revenue.map((item) => ({ month: item.month, revenue: item.revenue })),
  forecast: [
    { month: "2026-05", predicted_revenue: 914200 },
    { month: "2026-06", predicted_revenue: 938332 },
    { month: "2026-07", predicted_revenue: 962464 },
    { month: "2026-08", predicted_revenue: 986596 },
    { month: "2026-09", predicted_revenue: 1010728 },
    { month: "2026-10", predicted_revenue: 1034860 }
  ]
};

export const demoInsights = [
  {
    title: "Kerala is the strongest region",
    body: "Kerala generated the highest revenue and has the broadest active customer base.",
    severity: "positive",
    metric: "Regional revenue",
    recommendation: "Use this sales playbook in Karnataka and Maharashtra."
  },
  {
    title: "Software leads product revenue",
    body: "Software revenue is outperforming other categories with strong margin contribution.",
    severity: "positive",
    metric: "Category revenue",
    recommendation: "Protect renewal campaigns and add-on bundles."
  },
  {
    title: "Revenue needs attention",
    body: "Latest monthly revenue is below the recent peak, which can affect quarterly targets.",
    severity: "warning",
    metric: "Monthly growth",
    recommendation: "Review discounting and regional inventory before the next campaign."
  },
  {
    title: "Forecast indicates upward direction",
    body: "The model expects revenue to improve gradually across the next six months.",
    severity: "neutral",
    metric: "Forecast",
    recommendation: "Use this as a planning signal and retrain after new uploads."
  }
];

export const demoChurnRisk = [
  { customer_name: "Rivera Stores", last_order: "2025-05-30", orders: 1, revenue: 179400, risk_score: 82, risk_band: "High" },
  { customer_name: "Coastal Pharmacy", last_order: "2025-04-08", orders: 1, revenue: 109000, risk_score: 79, risk_band: "High" },
  { customer_name: "Urban Furnishings", last_order: "2025-03-28", orders: 1, revenue: 200880, risk_score: 76, risk_band: "High" },
  { customer_name: "Lotus Books", last_order: "2025-05-07", orders: 1, revenue: 100352, risk_score: 70, risk_band: "High" }
];

