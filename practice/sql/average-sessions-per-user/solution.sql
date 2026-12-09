SELECT
  COUNT(session_id) * 1.0 / COUNT(DISTINCT user_id) AS avg_sessions_per_user
FROM user_sessions
