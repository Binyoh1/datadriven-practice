WITH latency_rankings AS (
  SELECT
    endpoint,
    AVG(latency) AS avg_latency,
    DENSE_RANK() OVER (ORDER BY AVG(latency)) AS latency_rank
  FROM api_calls
  GROUP BY endpoint
)
SELECT
  endpoint,
  avg_latency
FROM latency_rankings
WHERE latency_rank <= 3;
