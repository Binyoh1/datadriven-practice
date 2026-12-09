SELECT
  DISTINCT metric_value
FROM employee_metrics
QUALIFY DENSE_RANK() OVER (ORDER BY metric_value DESC) <= 5
