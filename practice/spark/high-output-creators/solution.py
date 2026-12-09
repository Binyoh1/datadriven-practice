import pyspark.sql.functions as F

result = (
  content_items
  .groupBy('creator_id')
  .agg(
    F.avg('duration_seconds').alias('avg_duration'),
    F.sum('duration_seconds').alias('total_duration')
  )
  .filter(F.col('total_duration') >= 3600)
  .select(
    F.col('creator_id'),
    F.col('avg_duration')
  )
  .orderBy(F.desc('avg_duration'))
)
