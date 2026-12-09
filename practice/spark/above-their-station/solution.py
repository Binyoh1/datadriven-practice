import pyspark.sql.functions as F

employee_stats = (
  employees
  .select(
    F.col('emp_name').alias('employee_name'),
    F.col('salary').alias('employee_salary'),
    F.col('manager_id')
  )
)

result = (
  employee_stats
  .join(
    employees,
    on=employee_stats.manager_id == employees.employee_id,
    how="inner"
  )
  .filter(F.col('employee_salary') > F.col('salary'))
  .select(
    F.col('employee_name'),
    F.col('employee_salary'),
    F.col('emp_name').alias('manager_name'),
    F.col('salary').alias('manager_salary'),
    (F.col('employee_salary') - F.col('salary')).alias('salary_gap')
  )
  .sort(
    F.desc('salary_gap'),
    F.asc('employee_name')
  )
)
