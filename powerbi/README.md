# Power BI Integration

Use this folder to build the Power BI portion of the portfolio project.

## Suggested Power BI Pages

| Page | Visuals |
| --- | --- |
| Sales Overview | Revenue, profit, margin, monthly trend, forecast line |
| Customer Analytics | Top customers, active customers, repeat purchase behavior |
| Product Analytics | Category revenue, best sellers, discount impact |
| Region Performance | Revenue by region, profit by region, anomaly table |
| Executive Report | KPI cards, AI insights, forecast summary |

## Recommended Connection

1. Run the backend with PostgreSQL using Docker Compose.
2. Open Power BI Desktop.
3. Select **Get Data > PostgreSQL database**.
4. Connect to `localhost:5432`, database `analytics`.
5. Import the `sales_records`, `datasets`, and `users` tables.
6. Use the SQL in `sales_analytics_queries.sql` for calculated tables or direct query examples.

## Measures to Add

```DAX
Total Revenue = SUM(sales_records[revenue])
Total Profit = SUM(sales_records[profit])
Profit Margin = DIVIDE([Total Profit], [Total Revenue])
Average Order Value = DIVIDE([Total Revenue], DISTINCTCOUNT(sales_records[order_id]))
```

