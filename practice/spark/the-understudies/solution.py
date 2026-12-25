import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_salary_rank = Window.partitionBy('department').orderBy(F.desc('salary'))

result = (
  employees
  .withColumn(
    'salary_rank',
    F.dense_rank().over(ws_salary_rank)
  )
  .filter(F.col('salary_rank') == 5)
  .select(
    F.col('department'),
    F.col('salary').alias('fifth_highest_salary')
  )
  .distinct()
)
