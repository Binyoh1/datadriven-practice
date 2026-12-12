SELECT 
  job_name,
  rows_done
FROM (
  SELECT
    job_name,
    rows_done,
    started,
    MIN(started) OVER (PARTITION BY job_name) AS first_run
  FROM batch_jobs
)
WHERE started = first_run
ORDER BY job_name
