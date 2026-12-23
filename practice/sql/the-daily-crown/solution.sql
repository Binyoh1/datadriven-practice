SELECT
  u.username,
  SUM(t.total_amount) AS total_daily_spend,
  t.transaction_date
FROM users u
JOIN transactions t ON u.user_id = t.user_id
WHERE transaction_date BETWEEN '2026-03-01' AND '2026-05-31'
GROUP BY 
  u.username,
  t.transaction_date
QUALIFY RANK() OVER (
  PARTITION BY transaction_date
  ORDER BY total_daily_spend DESC
) = 1
ORDER BY 
  t.transaction_date,
  u.username
