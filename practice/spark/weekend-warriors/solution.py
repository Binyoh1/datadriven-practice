import pyspark.sql.functions as F

result = (
  event_data
  .groupBy('event_type')
  .agg(
    F.sum(F.when((F.weekday('event_timestamp')+1) >= 6, 1)).alias('weekend_count'),
    F.sum(F.when((F.weekday('event_timestamp')+1) < 6, 1)).alias('weekday_count')
  )
  .orderBy(F.desc('weekend_count'))
)
