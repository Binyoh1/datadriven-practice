import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_metric_rank = Window.partitionBy('department').orderBy(F.desc('metric_value'))

result = (
  employee_metrics
  .select(
    F.col('department'),
    F.col('metric_name'),
    F.col('metric_value'),
    F.rank().over(ws_metric_rank).alias('rnk')
  )
  .filter(F.col('rnk') == 1)
  .distinct()
  .orderBy(F.asc('department'))
)
