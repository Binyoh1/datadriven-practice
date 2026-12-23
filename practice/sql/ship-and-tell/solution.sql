SELECT
  LOWER(TRIM(svc_name)) AS svc_name,
  SUM(CASE WHEN LOWER(status) = 'success' THEN 1 ELSE 0 END) AS success_count,
  SUM(CASE WHEN LOWER(status) = 'failed' THEN 1 ELSE 0 END) AS failed_count,
  SUM(CASE WHEN LOWER(status) = 'rolled_back' THEN 1 ELSE 0 END) AS rolled_back_count
FROM deploy_logs
GROUP BY LOWER(TRIM(svc_name))
