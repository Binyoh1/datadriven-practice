SELECT
  CASE
    WHEN uptime >= 99.9 THEN 'Platinum'
    WHEN uptime BETWEEN 99.0 AND 99.89 THEN 'Gold'
    WHEN uptime BETWEEN 95.0 AND 98.99 THEN 'Silver'
    ELSE 'Bronze'
  END AS tier,
  MIN(latency) AS min_latency,
  AVG(latency) AS avg_latency,
  MAX(latency) AS max_latency
FROM svc_health
WHERE LOWER(status) <> 'degraded'
GROUP BY tier
ORDER BY avg_latency DESC
