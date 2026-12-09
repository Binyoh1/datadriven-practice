import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_region = Window.partitionBy('region')

valid_services = (
  svc_health
  .filter(
    (F.col('latency').isNotNull())
    & (F.col('region').startswith('us'))
  )
  .select(
    F.col('svc_name'),
    F.col('region'),
    F.col('latency'),
    F.max('latency').over(ws_region).alias('max_latency'),
    F.min('latency').over(ws_region).alias('min_latency')
  )
  .filter(
    (F.col('latency') == F.col('max_latency'))
    | (F.col('latency') == F.col('min_latency'))
  )
  .withColumn(
    'latency_type',
    F.when(F.col('latency') == F.col('max_latency'), F.lit("highest"))
      .when(F.col('latency') == F.col('min_latency'), F.lit("lowest"))
  )
  .select(
    F.col('svc_name'),
    F.col('region'),
    F.col('latency'),
    F.col('latency_type')
  )
  .orderBy(
    F.asc('region'),
    F.desc('latency')
  )
)
