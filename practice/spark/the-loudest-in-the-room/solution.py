import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_client_total = Window.orderBy(F.desc('total_blocked'))

result = (
  rate_limits
  .filter(F.col('endpoint') == F.lit("/api/v1/auth"))
  .groupBy('client')
  .agg(F.sum('blocked').alias('total_blocked'))
  .withColumn(
    'client_rank',
    F.dense_rank().over(ws_client_total)
  )
  .filter(F.col('client_rank') <= 2)
  .select(
    F.col('client'),
    F.col('total_blocked')
  )
)
