SELECT 
  LOWER(TRIM(u.username)) AS username,
  u.account_status,
  u.signup_date,
  us.session_start
FROM users u
LEFT JOIN user_sessions us ON u.user_id = us.user_id
ORDER BY 
  username,
  us.session_start
