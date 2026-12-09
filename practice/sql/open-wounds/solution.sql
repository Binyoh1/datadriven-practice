WITH oldest_unresolved AS (
SELECT 
  svc_name,
  MIN(fired_at) AS earliest_at
FROM alert_events
WHERE resolved IS NULL
GROUP BY svc_name
)
SELECT 
  ae.svc_name,
  ae.alert_id,
  ae.severity,
  ae.status,
  ae.fired_at
FROM alert_events ae
JOIN oldest_unresolved ou ON ae.svc_name = ou.svc_name
  AND ae.fired_at = ou.earliest_at
ORDER BY ae.svc_name
