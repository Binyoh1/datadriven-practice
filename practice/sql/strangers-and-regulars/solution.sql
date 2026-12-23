WITH session_counts AS (
  SELECT 
    user_id,
    COUNT(session_id) AS session_count
  FROM user_sessions
  GROUP BY user_id
)
SELECT 
  session_count,
  COUNT(user_id) AS user_count
FROM session_counts
GROUP BY session_count
ORDER BY session_count
