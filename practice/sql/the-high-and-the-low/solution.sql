WITH valid_services AS (
  SELECT 
    svc_name,
    region,
    latency,
    MAX(latency) OVER (PARTITION BY region) AS max_latency,
    MIN(latency) OVER (PARTITION BY region) AS min_latency
  FROM svc_health
  WHERE latency IS NOT NULL
    AND region LIKE 'us-%'
)
SELECT 
  svc_name,
  region,
  latency,
  CASE 
    WHEN latency = max_latency THEN 'highest'
    WHEN latency = min_latency THEN 'lowest'
  END AS latency_type
FROM valid_services
WHERE latency = max_latency
  OR latency = min_latency
ORDER BY 
  region,
  latency DESC;
