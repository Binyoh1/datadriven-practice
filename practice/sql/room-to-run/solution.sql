WITH job_ranking AS (
  SELECT 
    job_name,
    DENSE_RANK() OVER (ORDER BY SUM(rows_done) DESC) AS rnk
  FROM batch_jobs
  GROUP BY job_name
)
SELECT 
  job_name,
  rnk
FROM job_ranking
WHERE rnk <= 5
