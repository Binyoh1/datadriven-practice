SELECT 
  employee_id,
  emp_name,
  department,
  salary
FROM employees
QUALIFY DENSE_RANK() OVER (ORDER BY salary DESC) = 2
