import pyspark.sql.functions as F

second_highest = (
  employees
  .select(F.col('salary').alias('second_highest'))
  .distinct()
  .orderBy(F.desc('salary'))
  .limit(2)
  .offset(1)
)

result = (
  employees
  .crossJoin(second_highest)
  .filter(F.col('salary') == F.col('second_highest'))
  .select(
    F.col('employee_id'),
    F.col('emp_name'),
    F.col('department'),
    F.col('salary')
  )
)
