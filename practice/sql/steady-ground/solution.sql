WITH region_summary AS (
  SELECT 
    check_id,
    region,
    COALESCE(latency, 0) AS latency,
    uptime - (COALESCE(latency, 0) * 0.1) AS effective_hours
  FROM svc_health
  WHERE uptime IS NOT NULL
)
SELECT 
  region,
  ROUND(SUM(effective_hours), 2) AS total_effective_hours
FROM region_summary
GROUP BY region
QUALIFY DENSE_RANK() OVER (ORDER BY total_effective_hours DESC) <= 3
