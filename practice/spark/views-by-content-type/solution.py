import pyspark.sql.functions as F

result = (
  content_views
  .join(
    content_items,
    on='content_id',
    how="inner"
  )
  .groupBy('content_type')
  .agg(F.count('view_id').alias('view_count'))
)
