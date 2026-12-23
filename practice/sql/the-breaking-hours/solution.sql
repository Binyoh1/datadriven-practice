WITH status_summary AS (
  SELECT 
    status,
    CASE 
      WHEN HOUR(call_time) < 12 THEN 'Morning'
      WHEN HOUR(call_time) <= 15 THEN 'Early Afternoon'
      ELSE 'Late Afternoon'
    END AS time_segment,
    COUNT(call_id) AS call_count,
    COUNT(call_id) * 1.0 
    / (CASE
        WHEN HOUR(call_time) < 12 THEN 12
        WHEN HOUR(call_time) <= 15 THEN 4
        ELSE 8
    END) AS failures_per_hour
  FROM api_calls
  WHERE err_msg IS NOT NULL
  GROUP BY
    status,
    time_segment
),
failure_ranking AS (
  SELECT
    status,
    time_segment,
    call_count,
    failures_per_hour,
    DENSE_RANK() OVER(ORDER BY failures_per_hour DESC) AS failure_rank
  FROM status_summary
)
SELECT 
  status,
  time_segment,
  call_count,
  failures_per_hour
FROM failure_ranking
WHERE failure_rank <= 4
