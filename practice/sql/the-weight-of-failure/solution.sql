WITH valid_data_pipes AS (
  SELECT
    pipe_id,
    pipe_name,
    LOWER(status) AS status,
    rows_in - rows_out AS overhead
  FROM data_pipes
  WHERE LOWER(status) IN ('success', 'running', 'failed')
)
SELECT 
  pipe_name,
  AVG(overhead) AS avg_overhead,
  AVG(CASE WHEN status = 'failed' THEN overhead END) AS avg_failed_overhead
FROM valid_data_pipes
GROUP BY pipe_name
