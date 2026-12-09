SELECT 
  err_type,
  CASE 
    WHEN count = 0 THEN 'NONE'
    WHEN count <= 5 THEN 'LOW'
    WHEN count <= 20 THEN 'MODERATE'
    WHEN count <= 50 THEN 'HIGH'
    WHEN count > 50 THEN 'CRITICAL'
  END AS severity_label
FROM err_tracks
WHERE count IS NOT NULL
