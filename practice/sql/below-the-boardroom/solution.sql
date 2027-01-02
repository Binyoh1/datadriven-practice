WITH third_highest AS (
  SELECT DISTINCT
    salary
  FROM employees
  ORDER BY salary DESC
  OFFSET 2
  LIMIT 1
)
SELECT 
  employee_id, 
  emp_name, 
  department,
  salary
FROM employees
WHERE salary = (SELECT salary FROM third_highest)
