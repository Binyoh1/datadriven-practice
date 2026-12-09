SELECT
  e.emp_name AS employee_name,
  e.salary AS employee_salary,
  m.emp_name AS manager_name,
  m.salary AS manager_salary,
  (e.salary- m.salary) AS salary_gap
FROM employees e
JOIN employees m ON e.manager_id = m.employee_id
WHERE salary_gap > 0
ORDER BY 
  salary_gap DESC,
  e.emp_name;
