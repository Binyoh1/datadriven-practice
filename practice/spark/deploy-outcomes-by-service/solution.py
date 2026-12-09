import pyspark.sql.functions as F

result = (
  deploy_logs
  .groupBy(F.lower(F.trim('svc_name')).alias('svc_name'))
  .agg(
    F.sum(F.when(F.lower('status') == F.lit("success"), 1).otherwise(0))
      .alias('success_count'),
    F.sum(F.when(F.lower('status') == F.lit("failed"), 1).otherwise(0))
      .alias('failed_count'),
    F.sum(F.when(F.lower('status') == F.lit("rolled_back"), 1).otherwise(0))
      .alias('rolled_back_count')
  )
)
