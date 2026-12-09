import pyspark.sql.functions as F

result = (
  api_calls
  .groupBy(
    F.col('endpoint'),
    F.col('latency')
  )
  .agg(F.count('call_id').alias('num_vals'))
  .filter(F.col('num_vals') == 1)
  .groupBy('endpoint')
  .agg(F.max('latency').alias('max_latency'))
  .orderBy(F.desc('max_latency'))
)
