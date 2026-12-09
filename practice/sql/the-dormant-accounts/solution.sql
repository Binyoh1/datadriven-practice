SELECT 
  u.username,
  u.account_status,
  MAX(us.session_start) AS last_login,
  COALESCE(SUM(t.total_amount), 0) AS lifetime_spend
FROM users u
LEFT JOIN user_sessions us ON u.user_id = us.user_id
LEFT JOIN transactions t ON u.user_id = t.user_id
WHERE u.account_status = 'active'
GROUP BY 
  u.username,
  u.account_status
HAVING MAX(us.session_start) < CURRENT_TIMESTAMP() - INTERVAL '90 days'
  OR MAX(us.session_start) IS NULL
