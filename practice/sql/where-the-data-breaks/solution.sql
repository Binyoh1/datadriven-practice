SELECT
  tbl_name,
  COUNT(passed) AS failing_checks,
  SUM(
    CASE WHEN LOWER(severity) IN ('high', 'critical') THEN 1 
    ELSE 0 END
  ) AS high_severity_failures
FROM dq_checks
WHERE NOT passed
GROUP BY tbl_name
ORDER BY failing_checks DESC
