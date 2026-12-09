WITH user_averages AS (
  SELECT
    user_id,
    AVG(session_duration_sec) AS avg_duration
  FROM user_sessions
  WHERE user_id = 197
  GROUP BY user_id
)
SELECT 
  ua.user_id,
  ci.content_id,
  ci.duration_seconds
FROM content_items ci
CROSS JOIN user_averages ua
WHERE ci.duration_seconds <= ua.avg_duration
