SELECT 
  DATE(e.event_timestamp) AS event_date,
  u.age_bucket AS region,
  (
    SUM(CASE WHEN event_type IN ('error', 'crash') THEN 1 ELSE 0 END) * 1.0 
    / SUM(CASE WHEN event_type = 'open' THEN 1 ELSE 0 END)
  ) AS error_rate
FROM users u
JOIN event_data e ON u.user_id = e.user_id
WHERE event_type IN ('open', 'error', 'crash')
GROUP BY
  event_date,
  region
