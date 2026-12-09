SELECT 
  COUNT(check_id) AS low_severity_count_2026
FROM dq_checks
WHERE EXTRACT(YEAR FROM run_at) = 2026
  AND severity = 'low'
