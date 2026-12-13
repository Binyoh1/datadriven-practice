SELECT 
  DATE(start_at) AS run_date
FROM data_pipes
WHERE start_at < '2026-05-01'
  AND start_at IS NOT NULL
GROUP BY run_date
HAVING COUNT(*) >= 1
