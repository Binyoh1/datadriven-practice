SELECT 
  employee_id, 
  emp_name, 
  department,
  salary
FROM employees
WHERE salary = (
  SELECT DISTINCT
    salary
  FROM employees
  ORDER BY salary DESC
  OFFSET 2
  LIMIT 1
)
