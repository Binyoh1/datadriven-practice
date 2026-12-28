import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_salary_rank = Window.partitionBy('department').orderBy(F.desc('salary'))

result = (
  employees
  .withColumn(
    'salary_rank',
    F.rank().over(ws_salary_rank)
  )
  .filter(F.col('salary_rank') <= 10)
  .select(
    F.col('department'),
    F.col('employee_id'),
    F.col('emp_name'),
    F.col('salary')
  )
  .orderBy(
    F.asc('department'),
    F.desc('salary')
  )
)
