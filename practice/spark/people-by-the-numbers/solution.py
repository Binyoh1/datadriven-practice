import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_metric_value = Window.orderBy(F.desc('metric_value'))

result = (
  employee_metrics
  .select(F.col('metric_value'))
  .distinct()
  .withColumn(
    'metric_rank',
    F.dense_rank().over(ws_metric_value)
  )
  .filter(F.col('metric_rank') <= 5)
  .select(F.col('metric_value'))
  .orderBy(F.desc('metric_value'))
)
