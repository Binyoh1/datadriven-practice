import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_latency = Window.orderBy(F.asc('avg_latency'))

result = (
  api_calls
  .groupBy('endpoint')
  .agg(F.avg('latency').alias('avg_latency'))
  .withColumn(
    'latency_rank',
    F.dense_rank().over(ws_latency)
  )
  .filter(F.col('latency_rank') <= 3)
  .select(
    F.col('endpoint'),
    F.col('avg_latency')
  )
)
