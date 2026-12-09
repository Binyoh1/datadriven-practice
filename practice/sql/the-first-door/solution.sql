WITH user_events AS (
  SELECT 
    user_id,
    event_name AS first_event,
    RANK() OVER (
      PARTITION BY user_id 
      ORDER BY event_ts
    ) AS event_rank
  FROM app_event_deliveries
  WHERE user_id IS NOT NULL
)
SELECT DISTINCT 
  user_id,
  first_event
FROM user_events
WHERE event_rank = 1
