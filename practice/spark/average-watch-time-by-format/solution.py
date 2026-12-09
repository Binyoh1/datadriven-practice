import pyspark.sql.functions as F

result = (
  content_views
  .join(
    content_items,
    on='content_id',
    how="inner"
  )
  .groupBy('content_type')
  .agg(F.avg('watch_seconds').alias('avg_watch_time'))
  .orderBy(F.asc('content_type'))
)
