import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_region_hours = Window.orderBy(F.desc('total_effective_hours'))

result = (
  svc_health
  .filter(F.col('uptime').isNotNull())
  .withColumn(
    'effective_hours', 
    F.col('uptime') - (F.coalesce(F.col('latency'), 0) * 0.1)
  )
  .groupBy('region')
  .agg(F.round(F.sum('effective_hours'), 2).alias('total_effective_hours'))
  .withColumn(
    'region_rank',
    F.dense_rank().over(ws_region_hours)
  )
  .filter(F.col('region_rank') <= 3)
  .select(
    F.col('region'),
    F.col('total_effective_hours')
  )
)
