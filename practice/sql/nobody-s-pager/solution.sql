WITH clean_alert_events AS (
  SELECT
    alert_id,
    COALESCE(ack_by, 'unassigned') AS responder
  FROM alert_events
)
SELECT 
  responder,
  COUNT(alert_id) AS alert_count
FROM clean_alert_events
GROUP BY responder
