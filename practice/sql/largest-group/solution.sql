WITH department_counts AS (
  SELECT
    department,
    COUNT(employee_id) AS high_earner_count,
    RANK() OVER (ORDER BY COUNT(employee_id) DESC) AS department_rank
  FROM employees
  WHERE salary > 100000
  GROUP BY department
)
SELECT
  department,
  high_earner_count
FROM department_counts
WHERE department_rank = 1
