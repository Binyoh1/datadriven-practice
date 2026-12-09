WITH monthly_revenue AS (
  SELECT 
    TO_CHAR(transaction_date, 'yyyy-MM') AS month,
    SUM(total_amount) AS revenue
  FROM transactions
  GROUP BY month
)
SELECT 
  month,
  revenue,
  ROUND(
    (revenue - NULLIF(LAG(revenue, 1) OVER (ORDER BY month), 0)) * 100.0 
    / NULLIF(LAG(revenue, 1) OVER (ORDER BY month), 0),
    2
  ) AS pct_change
FROM monthly_revenue
