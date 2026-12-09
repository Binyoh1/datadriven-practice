WITH user_totals AS (
  SELECT 
    t.transaction_id,
    u.username,
    t.total_amount,
    SUM(t.total_amount) OVER (PARTITION BY u.user_id) AS user_spend
  FROM users u
  JOIN transactions t ON u.user_id = t.user_id
)
SELECT 
  transaction_id,
  username,
  total_amount,
  total_amount * 1.0 / user_spend AS spend_share
FROM user_totals
