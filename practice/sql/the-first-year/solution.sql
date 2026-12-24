SELECT 
  u.user_id,
  u.signup_date,
  COUNT(us.session_id) AS session_count
FROM users u
JOIN user_sessions us ON u.user_id = us.user_id
  AND us.session_start >= u.signup_date
  AND us.session_start <= u.signup_date + INTERVAL '365 days'
GROUP BY u.user_id
HAVING COUNT(us.session_id) >= 2
ORDER BY u.user_id
