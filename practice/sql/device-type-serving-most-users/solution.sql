WITH device_users AS (
  SELECT 
    d.device_type,
    COUNT(DISTINCT us.user_id) AS user_count
  FROM devices d
  JOIN user_sessions us ON d.device_id = us.device_id
  GROUP BY d.device_type
)
SELECT
  device_type,
  user_count
FROM device_users
WHERE user_count * 1.0 / (
  SELECT MAX(user_count)
  FROM device_users
) >= 0.9
