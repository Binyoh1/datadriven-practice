SELECT 
  event_type,
  SUM(CASE 
    WHEN EXTRACT(ISODOW FROM event_timestamp) >= 6 THEN 1 
  END) AS weekend_count,
  SUM(CASE 
    WHEN EXTRACT(ISODOW FROM event_timestamp) < 6 THEN 1 
  END) AS weekend_count
FROM event_data
GROUP BY event_type
ORDER BY weekend_count DESC
