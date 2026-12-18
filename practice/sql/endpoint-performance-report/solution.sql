SELECT 
  TRIM(TRIM(TRAILING endpoint, '/')) AS endpoint,
  COUNT(*) AS total_calls,
  ROUND(AVG(latency), 2) AS avg_latency,
  SUM(CASE WHEN latency > 500 THEN 1 ELSE 0 END) AS high_latency_count
FROM api_calls
GROUP BY TRIM(TRIM(TRAILING endpoint, '/'))
HAVING COUNT(call_id) > 80
