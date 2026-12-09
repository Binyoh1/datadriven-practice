SELECT 
  job_id,
  job_name,
  EXTRACT(EPOCH FROM ended - started) / 60 AS runtime
FROM batch_jobs
WHERE ended IS NULL
  OR ended < started
