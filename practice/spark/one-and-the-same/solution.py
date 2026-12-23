import pyspark.sql.functions as F

result = (
  deploy_logs
  .groupBy(
    F.trim(F.lower('svc_name')).alias('svc_name'),
    F.lower('status').alias('status')
  )
  .agg(F.sum('dur_secs').alias('total_duration'))
)
