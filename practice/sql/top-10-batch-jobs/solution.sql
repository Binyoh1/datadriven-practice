SELECT 
  job_name,
  DENSE_RANK() OVER (
    ORDER BY SUM(rows_done) DESC
  ) AS rnk
FROM batch_jobs
GROUP BY job_name
QUALIFY rnk <= 5
