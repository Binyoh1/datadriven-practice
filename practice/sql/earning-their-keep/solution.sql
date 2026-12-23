WITH total_payrolls AS (
  SELECT 
    department,
    SUM(salary) AS total_payroll
  FROM employees
  GROUP BY department
),
q1_metrics AS (
  SELECT
    department,
    SUM(metric_value) AS q1_metric_total
  FROM employee_metrics
  WHERE fiscal_quarter = 'Q1'
  GROUP BY department
)
SELECT 
  tp.department,
  tp.total_payroll,
  COALESCE(qm.q1_metric_total, 0)
FROM total_payrolls tp
LEFT JOIN q1_metrics qm ON qm.department = tp.department
