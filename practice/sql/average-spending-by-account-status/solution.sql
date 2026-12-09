WITH valid_users AS (
  SELECT 
    u.user_id,
    u.account_status,
    SUM(t.total_amount) AS total_spend
  FROM users u
  INNER JOIN transactions t ON u.user_id = t.user_id
  GROUP BY 
    u.user_id,
    u.account_status
)
SELECT 
  account_status,
  AVG(total_spend) AS avg_total_spending
FROM valid_users
GROUP BY account_status
