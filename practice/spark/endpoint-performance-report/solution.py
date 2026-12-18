import pyspark.sql.functions as F

result = (
  api_calls
  .groupBy(F.trim(F.rtrim(F.col('endpoint'), F.lit("/"))).alias('endpoint'))
  .agg(
    F.count('call_id').alias('total_calls'),
    F.round(F.avg('latency'), 2).alias('avg_latency'),
    F.sum(F.when(F.col('latency') > 500, 1).otherwise(0)).alias('high_latency_count')
  )
  .filter(F.col('total_calls') >= 80)
)
