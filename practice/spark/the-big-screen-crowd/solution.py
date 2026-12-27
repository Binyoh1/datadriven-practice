import pyspark.sql.functions as F

result = (
  devices.filter(F.col('device_type').isin("desktop", "tablet", "smart_tv"))
  .join(
    user_sessions,
    on='device_id',
    how="inner"
  )
  .groupBy(F.to_date('session_start').alias('session_date'))
  .agg(F.count_distinct('user_id').alias('user_count'))
)
