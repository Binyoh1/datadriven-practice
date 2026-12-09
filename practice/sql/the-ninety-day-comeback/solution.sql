WITH first_sessions AS (
  SELECT 
    user_id,
    MIN(DATE(session_start)) AS first_session,
    COUNT(DISTINCT user_id) OVER () AS total_users
  FROM user_sessions
  GROUP BY user_id
)
SELECT 
  COUNT(DISTINCT fs.user_id) * 1.0 / MIN(fs.total_users) AS retention_rate
FROM first_sessions fs
JOIN user_sessions us ON fs.user_id = us.user_id
  AND fs.first_session < DATE(us.session_start)
  AND fs.first_session + INTERVAL '90 days' >= DATE(us.session_start)
