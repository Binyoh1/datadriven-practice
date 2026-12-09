import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_svc = (
  Window
  .partitionBy('svc_name')
    .orderBy(F.asc('checked'))
    .rowsBetween(-6, Window.currentRow)
)

result = (
  svc_health
  .select(
    F.col('svc_name'),
    F.col('checked'),
    F.col('latency'),
    F.avg('latency').over(ws_svc).alias('rolling_avg')
  )
  .orderBy(
    F.asc('svc_name'),
    F.asc('checked')
  )
)
