import pyspark.sql.functions as F

results = (
  deploy_logs
  .filter(F.lower('status') == "failed")
  .select(
    F.col('log_id'),
    F.lower('env_name')
  )
)
