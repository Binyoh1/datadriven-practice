WITH quarterly_avgs AS (
  SELECT 
    CONCAT(TO_CHAR(call_time, 'yyyy-'), 'Q', EXTRACT(QUARTER FROM call_time)) AS quarter,
    AVG(latency) AS avg_latency
  FROM api_calls
  WHERE YEAR(call_time) < 2026
    AND endpoint = '/api/v1/orders'
  GROUP BY 
    quarter
),
quarters AS (
  SELECT DISTINCT
    CONCAT(TO_CHAR(call_time, 'yyyy-'), 'Q', EXTRACT(QUARTER FROM call_time)) AS quarter
  FROM api_calls
  WHERE YEAR(call_time) < 2026
)
SELECT
  q.quarter,
  COALESCE(qa.avg_latency, 120) AS avg_latency,
  LAG(COALESCE(qa.avg_latency, 120), 1) OVER (ORDER BY q.quarter) AS prev_avg_latency,
  (
    COALESCE(qa.avg_latency, 120) 
    - LAG(COALESCE(qa.avg_latency, 120), 1) OVER (ORDER BY q.quarter)
  ) AS qoq_change
FROM quarters q
LEFT JOIN quarterly_avgs qa ON q.quarter = qa.quarter
ORDER BY q.quarter
