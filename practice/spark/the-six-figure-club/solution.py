import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_department = Window.orderBy(F.desc('high_earner_count'))

department_counts = (
  employees
  .filter(F.col('salary') > 100000)
  .groupBy('department')
  .agg(F.count('employee_id').alias('high_earner_count'))
  .withColumn(
    'department_rank',
    F.rank().over(ws_department)
  )
  .filter(F.col('department_rank') == 1)
  .select(
    F.col('department'),
    F.col('high_earner_count')
  )
)
