WITH daily_errors AS (
  SELECT
    STRFTIME('%Y-%m-%d', first_at) AS error_date,
    COUNT(err_id) AS error_count,
    LAG(COUNT(err_id)) OVER (ORDER BY STRFTIME('%Y-%m-%d', first_at)) AS prev_count
  FROM err_tracks
  GROUP BY error_date
)
SELECT 
  error_date,
  error_count,
  prev_count,
  error_count - prev_count AS day_over_day_change
FROM daily_errors
