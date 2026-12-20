WITH critical_counts AS (
  SELECT
    svc_name,
    COUNT(alert_id) AS critical_alerts
  FROM alert_events
  WHERE LOWER(severity) = 'critical'
  GROUP BY svc_name
)
SELECT 
  ae.*,
  cc.critical_alerts
FROM alert_events ae
JOIN critical_counts cc ON ae.svc_name= cc.svc_name
  AND cc.critical_alerts = (
    SELECT MAX(critical_alerts)
    FROM critical_counts
  )
