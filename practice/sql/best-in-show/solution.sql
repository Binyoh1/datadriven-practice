SELECT DISTINCT 
  department,
  metric_name,
  metric_value,
  RANK() OVER (
    PARTITION BY department
    ORDER BY metric_value DESC
  ) AS rnk
FROM employee_metrics
QUALIFY rnk = 1
ORDER BY department
