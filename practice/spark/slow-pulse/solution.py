import pyspark.sql.functions as F

result = (
  svc_health
  .filter(F.lower('status') != F.lit("degraded"))
  .groupBy(
    F.when(F.col('uptime') >= 99.9, F.lit("Platinum"))
      .when(F.col('uptime').between(99.0, 99.89), F.lit("Gold"))
      .when(F.col('uptime').between(95.0, 98.99), F.lit("Silver"))
      .otherwise(F.lit("Bronze"))
      .alias('tier')
  )
  .agg(
    F.min('latency').alias('min_latency'),
    F.avg('latency').alias('avg_latency'),
    F.max('latency').alias('max_latency')
  )
  .orderBy(F.desc('avg_latency'))
)
