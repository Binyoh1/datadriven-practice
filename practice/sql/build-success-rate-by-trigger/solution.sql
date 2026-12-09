SELECT
  trigger,
  COUNT(build_id) AS total_builds,
  (
    SUM(CASE WHEN status = 'success' THEN 1 END)::DECIMAL 
    / COUNT(build_id)
  ) AS success_rate
FROM ci_builds
GROUP BY trigger
