SELECT
  STRFTIME('%Y-%m', bill_date) AS billing_month,
  SUM(amount) AS total_spend
FROM cloud_costs
GROUP BY billing_month
QUALIFY ROW_NUMBER() OVER (ORDER BY total_spend DESC) = 1
