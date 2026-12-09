SELECT
  d.device_type,
  AVG(s.session_duration_sec) AS avg_duration,
  MAX(s.session_duration_sec) AS max_duration,
  COUNT(s.session_id) AS session_count
FROM devices d
JOIN user_sessions s ON d.device_id = s.device_id
GROUP BY 
  d.device_type
HAVING COUNT(s.session_id) >= 35;
