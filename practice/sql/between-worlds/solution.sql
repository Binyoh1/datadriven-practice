WITH valid_sessions AS (
  SELECT 
    us.user_id,
    d.os_name,
    d.device_type,
    us.session_start
  FROM devices d
  JOIN user_sessions us ON d.device_id = us.device_id
)
SELECT 
  *
FROM valid_sessions
WHERE user_id IN (
  SELECT user_id
  FROM valid_sessions
  GROUP BY user_id
  HAVING COUNT(DISTINCT device_type) > 1
)
