import pyspark.sql.functions as F

result = (
  event_data
  .groupBy(F.month('event_timestamp').alias('month'))
  .agg(F.count('event_id').alias('event_count'))
  .orderBy(F.asc('month'))
)
