-- Monthly revenue and profit
SELECT
  DATE_TRUNC('month', order_date) AS month,
  SUM(revenue) AS total_revenue,
  SUM(profit) AS total_profit,
  COUNT(DISTINCT order_id) AS orders
FROM sales_records
GROUP BY 1
ORDER BY 1;

-- Region performance
SELECT
  region,
  SUM(revenue) AS revenue,
  SUM(profit) AS profit,
  COUNT(DISTINCT customer_id) AS customers
FROM sales_records
GROUP BY region
ORDER BY revenue DESC;

-- Category trend
SELECT
  category,
  DATE_TRUNC('month', order_date) AS month,
  SUM(revenue) AS revenue,
  SUM(profit) AS profit
FROM sales_records
GROUP BY category, DATE_TRUNC('month', order_date)
ORDER BY month, revenue DESC;

-- Top customers
SELECT
  customer_id,
  customer_name,
  SUM(revenue) AS revenue,
  SUM(profit) AS profit,
  COUNT(DISTINCT order_id) AS orders
FROM sales_records
GROUP BY customer_id, customer_name
ORDER BY revenue DESC
LIMIT 20;

