import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_format = Window.orderBy(F.desc('num_items'))

valid_formats = (
  users
  .join(
    content_items,
    on=users.user_id == content_items.creator_id,
    how="inner"
  )
  .groupBy('content_type')
  .agg(F.count('content_id').alias('num_items'))
  .withColumn(
    'format_rank',
    F.dense_rank().over(ws_format)
  )
  .filter(F.col('format_rank') == 2)
)

result = (
  valid_formats
  .join(
    content_items,
    on='content_type',
    how="inner"
  )
  .select(
    F.col('content_id'),
    F.col('title'),
    F.col('content_type'),
    F.col('duration_seconds'),
    F.col('creator_id'),
    F.col('publish_date')
  )
)
