SELECT 
  tbl_name,
  AVG(passed) AS pass_rate
FROM dq_checks
WHERE fail_pct IS NOT NULL
GROUP BY tbl_name
