WITH pipe_summary AS (
  SELECT 
    pipe_name,
    AVG(dur_secs) AS avg_duration,
    AVG(rows_out - (rows_in * 0.1)) AS avg_net_output
  FROM data_pipes
  WHERE dur_secs IS NOT NULL
    AND rows_in IS NOT NULL
    AND rows_out IS NOT NULL
  GROUP BY pipe_name
),
correlation_stats AS (
  SELECT 
    COUNT(*) AS n,
    SUM(avg_duration * avg_net_output) AS sum_xy,
    SUM(avg_duration) AS sum_x,
    SUM(avg_net_output) AS  sum_y,
    SUM(POWER(avg_duration, 2)) AS sum_x2,
    SUM(POWER(avg_net_output, 2)) AS sum_y2
  FROM pipe_summary
)
SELECT 
  ROUND((n * sum_xy - sum_x * sum_y)
  / NULLIF(
      SQRT((n * sum_x2 - POWER(sum_x, 2)) * (n * sum_y2 - POWER(sum_y, 2))),
      0
  ), 2) AS correlation
FROM correlation_stats
