import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_daily_rank = Window.partitionBy('call_day').orderBy(F.desc('call_count'))

result = (
  api_calls
  .groupBy(
    F.to_date('call_time').alias('call_day'),
    F.trim('endpoint').alias('endpoint')
  )
  .agg(F.count('call_id').alias('call_count'))
  .withColumn(
    'rnk',
    F.dense_rank().over(ws_daily_rank)
  )
  .filter(F.col('rnk') <= 3)
  .select(
    F.col('call_day'),
    F.col('endpoint'),
    F.col('rnk')
  )
)
