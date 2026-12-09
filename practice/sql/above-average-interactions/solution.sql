WITH session_counts AS (
  SELECT 
    user_id,
    COUNT(session_id) AS total_sessions
  FROM user_sessions
  GROUP BY user_id
)
SELECT 
  user_id,
  total_sessions
FROM session_counts
QUALIFY AVG(total_sessions) OVER () < total_sessions
ORDER BY 
  total_sessions DESC,
  user_id
