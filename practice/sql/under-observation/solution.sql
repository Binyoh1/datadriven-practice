WITH deploy_summary AS (
  SELECT 
    dl.svc_name,
    COUNT(CASE WHEN EXTRACT(YEAR FROM dl.deploy_at) = 2025 THEN log_id END) AS deploys_2025,
    COUNT(CASE WHEN EXTRACT(YEAR FROM dl.deploy_at) = 2026 THEN log_id END) AS deploys_2026
  FROM deploy_logs dl
  JOIN (
    SELECT DISTINCT svc_name
    FROM svc_health
  ) sh ON dl.svc_name = sh.svc_name
  GROUP BY dl.svc_name
)
SELECT
  svc_name,
  deploys_2026 - deploys_2025 AS deploy_growth
FROM deploy_summary
ORDER BY deploy_growth DESC
LIMIT 1
