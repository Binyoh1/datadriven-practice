SELECT 
  job_name,
  SUM(rows_done) AS total_rows,
  CASE 
    WHEN SUM(rows_done) >= 700000000 THEN 'Outstanding'
    WHEN SUM(rows_done) >= 350000000 THEN 'Satisfactory'
    WHEN SUM(rows_done) >= 200000000 THEN 'Unsatisfactory'
    ELSE 'Poor'
  END AS performance_tier
FROM batch_jobs
GROUP BY job_name
