SELECT
  u.username,
  COUNT(us.session_id) AS session_count
FROM users u
JOIN user_sessions us ON u.user_id = us.user_id
GROUP BY u.username
HAVING COUNT(us.session_id) >= 3
ORDER BY 
  session_count DESC,
  u.username
