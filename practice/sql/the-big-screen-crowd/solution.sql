SELECT 
  DATE(us.session_start) AS session_date,
  COUNT(DISTINCT us.user_id) AS user_count
FROM user_sessions us
JOIN devices d ON d.device_id = us.device_id
  AND d.device_type IN ('desktop', 'tablet', 'smart_tv')
GROUP BY session_date
