WITH salary_ranking AS (
  SELECT 
    employee_id,
    emp_name,
    department,
    salary,
    DENSE_RANK() OVER (ORDER BY salary DESC) AS salary_rank
  FROM employees
)
SELECT 
  employee_id, 
  emp_name, 
  department,
  salary
FROM salary_ranking
WHERE salary_rank = 3
