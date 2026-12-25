import pyspark.sql.functions as F

result = (
  api_calls
  .filter(F.col('latency').isNotNull())
  .select(
    F.col('endpoint'),
    F.col('latency'),
    F.when(F.col('latency') < 100, F.lit("fast"))
      .when(F.col('latency') <= 500, F.lit("normal"))
      .otherwise(F.lit("slow"))
      .alias('latency_bucket')
  )
)
