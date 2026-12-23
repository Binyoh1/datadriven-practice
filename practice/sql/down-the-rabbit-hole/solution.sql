WITH active_users AS (
  SELECT 
    user_id,
    username
  FROM users
  WHERE account_status = 'active'
),
user_pages AS (
  SELECT 
    user_id,
    COUNT(session_id) AS session_count,
    SUM(pages_viewed) AS total_pages
  FROM user_sessions
  GROUP BY user_id
  HAVING COUNT(session_id) >= 3
    AND AVG(pages_viewed) >= 25
)
SELECT
  au.user_id,
  au.username,
  up.session_count,
  up.total_pages
FROM active_users au
JOIN user_pages up ON au.user_id = up.user_id
ORDER BY up.total_pages DESC
