SELECT 
  bj.job_name,
  bj.rows_done
FROM batch_jobs bj
JOIN (
  SELECT 
    job_name,
    MIN(started) AS first_run
  FROM batch_jobs
  GROUP BY job_name
) AS fr ON bj.job_name = fr.job_name
  AND bj.started = fr.first_run
ORDER BY bj.job_name
