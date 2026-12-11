SELECT 
  department,
  COUNT(metric_value) AS valid_readings,
  MIN(metric_value) AS min_metric,
  MAX(metric_value) AS max_metric,
  AVG(metric_value) AS avg_metric,
  MAX(metric_value) - MIN(metric_value) AS spread
FROM employee_metrics
GROUP BY department
