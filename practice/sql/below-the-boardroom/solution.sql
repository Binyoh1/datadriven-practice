SELECT 
  employee_id, 
  emp_name, 
  department,
  salary
FROM (
  SELECT 
    employee_id,
    emp_name,
    department,
    salary,
    DENSE_RANK() OVER (ORDER BY salary DESC) AS salary_rank
  FROM employees
)
WHERE salary_rank = 3
