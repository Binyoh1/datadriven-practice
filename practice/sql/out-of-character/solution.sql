WITH regular_customers AS (
  SELECT 
    user_id,
    MIN(total_amount) AS low_amount,
    MAX(total_amount) AS high_amount
  FROM transactions
  GROUP BY user_id
  HAVING COUNT(transaction_id) > 12
)
SELECT 
  u.username,
  rc.low_amount,
  rc.high_amount,
  ROUND((rc.high_amount - rc.low_amount) * 100.0 / rc.high_amount, 1) AS spread_pct
FROM users u
JOIN regular_customers rc ON u.user_id = rc.user_id
ORDER BY spread_pct DESC
