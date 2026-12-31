import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_salary_rank = Window.orderBy(F.desc('salary'))

result = (
  employees
  .withColumn(
    'salary_rank',
    F.dense_rank().over(ws_salary_rank)
  )
  .filter(F.col('salary_rank') == 2)
  .select(
    F.col('employee_id'),
    F.col('emp_name'),
    F.col('department'),
    F.col('salary')
  )
)
