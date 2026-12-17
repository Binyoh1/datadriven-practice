WITH daily_ranking AS (
  SELECT 
    DATE(call_time) AS call_day,
    LOWER(TRIM(endpoint)) AS endpoint,
    DENSE_RANK() OVER (
      PARTITION BY DATE(call_time)
      ORDER BY COUNT(call_id) DESC
    ) AS rnk
  FROM api_calls
  GROUP BY 
    call_day,
    endpoint
)
SELECT 
  call_day,
  endpoint,
  rnk
FROM daily_ranking
WHERE rnk <= 3
