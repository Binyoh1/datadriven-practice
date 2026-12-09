import pyspark.sql.functions as F

result = (
  users.filter(F.col('age_bucket') == F.lit("25-34"))
  .join(
    user_sessions,
    on='user_id',
    how="inner"
  )
  .join(
    devices,
    on='device_id',
    how="inner"
  )
  .groupBy('device_type')
  .agg(F.count_distinct('device_id').alias('device_count'))
  .orderBy(F.desc('device_count'))
)
