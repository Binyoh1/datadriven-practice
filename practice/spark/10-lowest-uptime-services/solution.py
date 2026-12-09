import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_svc = Window.orderBy(F.asc('min_uptime'))

result = (
  svc_health
  .groupBy('svc_name')
  .agg(F.min('uptime').alias('min_uptime'))
  .withColumn(
    'uptime_rank',
    F.dense_rank().over(ws_svc)
  )
  .filter(F.col('uptime_rank') <= 10)
  .select(
    F.col('svc_name'),
    F.col('min_uptime')
  )
)
