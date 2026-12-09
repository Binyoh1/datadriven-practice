WITH valid_svc AS (
  SELECT
    STRFTIME('%Y-%m', bill_date) AS month,
    svc_name,
    SUM(amount) AS total_amount
  FROM cloud_costs
  WHERE acct_id IS NOT NULL
  GROUP BY 
    month,
    svc_name
)
SELECT
  month,
  (
    SUM(CASE WHEN total_amount > 100 THEN 1 ELSE 0 END) * 100 
    / COUNT(svc_name)
  ) AS pct_hitting_threhold
FROM valid_svc
GROUP BY month
