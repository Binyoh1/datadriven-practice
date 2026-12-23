import pyspark.sql.functions as F

result = (
  devices
  .filter(F.col('browser').isNotNull())
  .groupBy(
    F.col('device_type'),
    F.col('os_name')
  )
  .agg(F.count('device_id').alias('device_count'))
  .filter(F.col('device_count') >= 3)
)
