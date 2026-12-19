SELECT 
  MONTH(event_timestamp) AS month,
  COUNT(event_id) AS event_count
FROM event_data
GROUP BY MONTH(event_timestamp)
