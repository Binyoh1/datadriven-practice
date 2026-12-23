import pyspark.sql.functions as F

result = (
  devices
  .select(
    F.col('device_id'),
    F.col('device_type')
  )
  .join(
    user_sessions
    .select(
      F.col('session_id'),
      F.col('device_id'),
      F.col('session_duration_sec')
    ),
    on='device_id',
    how="inner"
  )
  .groupBy('device_type')
  .agg(
    F.avg('session_duration_sec').alias('avg_duration'),
    F.max('session_duration_sec').alias('max_duration'),
    F.count('session_id').alias('session_count')
  )
  .filter(F.col('session_count') >= 35)
)
