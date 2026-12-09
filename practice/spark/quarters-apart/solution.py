import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_quarter = Window.orderBy(F.asc('quarter'))

quarterly_avgs = (
  api_calls
  .filter(
    (F.year('call_time') < 2026)
    & (F.col('endpoint') == F.lit("/api/v1/orders"))
  )
  .groupBy(
    F.concat(
      F.year('call_time').cast("string"), 
      F.lit("-Q"), 
      F.quarter('call_time').cast("string")
    ).alias('quarter')
  )
  .agg(F.avg('latency').alias('avg_latency'))
)

quarters = (
  api_calls
  .filter(F.year('call_time') < 2026)
  .select(
    F.concat(
      F.year('call_time').cast("string"),
      F.lit("-Q"),
      F.quarter('call_time').cast("string")
    ).alias('quarter')
  )
  .distinct()
)

result = (
  quarters
  .join(
    quarterly_avgs,
    on='quarter',
    how="left"
  )
  .select(
    F.col('quarter'),
    F.coalesce(F.col('avg_latency'), 120).alias('avg_latency'),
  )
  .withColumns({
    'prev_avg_latency': F.lag(F.col('avg_latency'), 1).over(ws_quarter),
    'qoq_change': (
      F.col('avg_latency') - F.lag(F.col('avg_latency'), 1).over(ws_quarter)
    )
  })
)
