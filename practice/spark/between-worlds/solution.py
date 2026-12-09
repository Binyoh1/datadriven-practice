import pyspark.sql.functions as F

valid_sessions = (
  devices
  .join(
    user_sessions,
    on='device_id',
    how="inner"
  )
  .select(
    F.col('user_id'),
    F.col('os_name'),
    F.col('device_type'),
    F.col('session_start')
  )
)

valid_users = (
  valid_sessions
  .groupBy('user_id')
  .agg(F.count_distinct('device_type').alias('unique_devices'))
  .filter(F.col('unique_devices') > 1)
  .select('user_id')
)

result = (
  valid_sessions
  .join(
    valid_users,
    on='user_id',
    how="inner"
  )
)
