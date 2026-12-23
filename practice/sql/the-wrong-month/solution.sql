SELECT
  STRFTIME('%m', start_at) AS month,
  COUNT(pipe_id) as pipeline_runs
FROM data_pipes
WHERE dur_secs IS NOT NULL
GROUP BY month
ORDER BY pipeline_runs DESC
LIMIT 1
