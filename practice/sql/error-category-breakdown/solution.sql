SELECT 
  CASE 
    WHEN LOWER(err_type) LIKE '%memory%' THEN 'memory'
    WHEN LOWER(err_type) LIKE '%timeout%' THEN 'timeout'
    ELSE 'other'
  END AS error_category,
  COUNT(LOWER(err_type)) AS track_count
FROM err_tracks
GROUP BY error_category
