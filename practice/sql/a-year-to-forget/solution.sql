SELECT
  svc_name,
  STRFTIME('%Y', checked) AS year,
  COUNT(check_id) AS check_count,
  MAX(STRFTIME('%Y-%m', checked)) AS last_trouble_month
FROM svc_health
WHERE LOWER(status) <> 'healthy'
GROUP BY svc_name, year
QUALIFY RANK() OVER (
  PARTITION BY svc_name
  ORDER BY check_count DESC
) = 1
