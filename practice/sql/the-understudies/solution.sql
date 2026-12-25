SELECT DISTINCT
  department,
  salary AS fifth_highest_salary
FROM (
  SELECT 
    department,
    salary,
    DENSE_RANK() OVER (
      PARTITION BY department
      ORDER BY salary DESC
    ) AS salary_rank
  FROM employees
)
WHERE salary_rank = 5
