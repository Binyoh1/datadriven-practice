import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_region = Window.partitionBy('region')

result  = (
  svc_health
  .select(
    F.col('svc_name'),
    F.col('region'),
    F.col('latency'),
    F.avg('latency').over(ws_region).alias('avg_region_latency')
  )
  .sort(
    F.asc('region'),
    F.asc('svc_name'),
    F.asc('latency')
  )
)
