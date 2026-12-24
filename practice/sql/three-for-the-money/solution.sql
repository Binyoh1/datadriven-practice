WITH marketing_employees AS (
  SELECT 
    employee_id,
    salary
  FROM employees
  WHERE department = 'Marketing'
)
SELECT 
  e1.employee_id AS first_employee,
  e2.employee_id AS second_employee,
  e3.employee_id AS third_employee,
  (e1.salary + e2.salary + e3.salary) AS total_salary
FROM marketing_employees e1
JOIN marketing_employees e2 ON e1.employee_id < e2.employee_id
JOIN marketing_employees e3 ON e1.employee_id < e3.employee_id 
  AND e2.employee_id < e3.employee_id
WHERE (e1.salary + e2.salary + e3.salary) <= 300000
