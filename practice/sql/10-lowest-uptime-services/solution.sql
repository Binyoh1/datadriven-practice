WITH svc_rankings AS(
SELECT
    svc_name,
    MIN(uptime) AS min_uptime,
    DENSE_RANK() OVER (ORDER BY MIN(uptime)) AS uptime_rank
  FROM svc_health
  WHERE uptime IS NOT NULL
  GROUP BY svc_name
  QUALIFY uptime_rank <= 10
)
SELECT 
  svc_name,
  min_uptime
FROM svc_rankings
