SELECT 
  CASE 
    WHEN EXTRACT(ISODOW FROM log_timestamp) = 1 THEN 'Monday'
    WHEN EXTRACT(ISODOW FROM log_timestamp) = 2 THEN 'Tuesday'
    WHEN EXTRACT(ISODOW FROM log_timestamp) = 3 THEN 'Wednesday'
    WHEN EXTRACT(ISODOW FROM log_timestamp) = 4 THEN 'Thursday'
    WHEN EXTRACT(ISODOW FROM log_timestamp) = 5 THEN 'Friday'
    WHEN EXTRACT(ISODOW FROM log_timestamp) = 6 THEN 'Saturday'
    WHEN EXTRACT(ISODOW FROM log_timestamp) = 7 THEN 'Sunday'
  END AS day_of_week,
  COUNT(log_id) AS entry_count
FROM server_logs
GROUP BY day_of_week
