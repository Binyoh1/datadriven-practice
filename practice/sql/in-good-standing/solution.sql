WITH active_users AS (
  SELECT
    user_id,
    account_status
  FROM users
  WHERE account_status = 'active'
)
SELECT 
  COUNT(DISTINCT au.user_id) AS active_users_with_transactions
FROM active_users au
JOIN transactions t ON au.user_id = t.user_id
WHERE t.transaction_date < '2026-05-01' 
  AND t.transaction_date >= '2026-04-01'
