import pyspark.sql.functions as F

result = (
  employees
  .filter(
    F.col('salary') == (
      employees.select(F.col('salary'))
      .distinct()
      .orderBy(F.desc('salary'))
      .limit(2)
      .offset(1)
    )
  )
  .select(
    F.col('employee_id'),
    F.col('emp_name'),
    F.col('department'),
    F.col('salary')
  )
)
