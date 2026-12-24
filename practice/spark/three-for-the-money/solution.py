import pyspark.sql.functions as F

marketing_employees = (
  employees
  .filter(F.col('department') == F.lit("Marketing"))
  .select(
    F.col('employee_id'),
    F.col('salary')
  )
)

result = (
  marketing_employees.alias('e1')
  .join(
    marketing_employees.alias('e2'),
    on=(F.col('e1.employee_id') < F.col('e2.employee_id')),
    how="inner"
  )
  .join(
    marketing_employees.alias('e3'),
    on=(
      (F.col('e1.employee_id') < F.col('e2.employee_id'))
      & (F.col('e2.employee_id') < F.col('e3.employee_id'))
    ),
    how="inner"
  )
  .select(
    F.col('e1.employee_id').alias('first_employee'),
    F.col('e2.employee_id').alias('second_employee'),
    F.col('e3.employee_id').alias('third_employee'),
    (F.col('e1.salary') + F.col('e2.salary') + F.col('e3.salary'))
      .alias('total_salary')
  )
  .filter(F.col('total_salary') <= 300000)
)
