import pyspark.sql.functions as F

device_users = (
  devices
  .join(
    user_sessions,
    on='device_id',
    how="inner"
  )
  .groupBy('device_type')
  .agg(F.count_distinct('user_id').alias('user_count'))
)

max_users = (device_users.agg(F.max('user_count').alias('max_users')))

result = (
  device_users
  .crossJoin(max_users)
  .filter(
    (F.col('user_count') / F.col('max_users')) >= 0.9
  )
  .select(
    F.col('device_type'),
    F.col('user_count')
  )
)
