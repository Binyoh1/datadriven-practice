SELECT 
  endpoint,
  latency,
  CASE 
    WHEN latency < 100 THEN 'fast'
    WHEN latency <= 500 THEN 'normal'
    ELSE 'slow'
  END AS latency_bucket
FROM api_calls
WHERE latency IS NOT NULL
