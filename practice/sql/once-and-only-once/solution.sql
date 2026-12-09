SELECT 
  endpoint,
  MAX(latency) AS max_latency
FROM (
  SELECT 
    endpoint,
    latency
  FROM api_calls
  GROUP BY 
    endpoint,
    latency
  HAVING COUNT(call_id) = 1
) AS unique_vals
GROUP BY endpoint
ORDER BY max_latency DESC
