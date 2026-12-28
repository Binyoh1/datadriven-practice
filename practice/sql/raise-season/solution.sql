WITH salary_ranking AS (
  SELECT 
    department,
    employee_id,
    emp_name,
    salary,
    ROW_NUMBER() OVER (
      PARTITION BY department
      ORDER BY salary DESC
    ) AS salary_rank
  FROM employees
  ORDER BY 
    department,
    salary DESC
)
SELECT 
  department,
  employee_id,
  emp_name,
  salary
FROM salary_ranking 
WHERE salary_rank <= 10
