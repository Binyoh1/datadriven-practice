import pyspark.sql.functions as F

third_highest = (
  employees
  .select(F.col('salary').alias('third_highest'))
  .distinct()
  .orderBy(F.desc('third_highest'))
  .limit(3)
  .offset(2)
)

result = (
  employees
  .crossJoin(third_highest)
  .filter(F.col('salary') == F.col('third_highest'))
  .select(
    F.col('employee_id'),
    F.col('emp_name'),
    F.col('department'),
    F.col('salary')
  )
)
