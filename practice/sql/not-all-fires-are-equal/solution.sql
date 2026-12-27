WITH valid_svc AS (
  SELECT DISTINCT 
    svc_name
  FROM svc_health
)
SELECT 
  LOWER(a.severity) AS severity,
  ROUND(COUNT(a.alert_id) * 1.0 / COUNT(DISTINCT a.svc_name), 1) AS avg_alert_count
FROM alert_events a
JOIN valid_svc v ON a.svc_name = v.svc_name
  AND YEAR(a.fired_at) = 2026
GROUP BY LOWER(a.severity)
HAVING COUNT(alert_id) > 1
