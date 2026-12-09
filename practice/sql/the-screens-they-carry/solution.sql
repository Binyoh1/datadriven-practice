SELECT 
  d.device_type,
  COUNT(DISTINCT us.device_id) AS device_count
FROM users u
JOIN user_sessions us ON u.user_id = us.user_id
JOIN devices d ON us.device_id = d.device_id
  AND u.age_bucket = '25-34'
GROUP BY d.device_type
ORDER BY device_count DESC
