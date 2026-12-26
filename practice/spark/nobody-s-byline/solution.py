import pyspark.sql.functions as F

result = (
  content_items
  .filter(F.col('creator_id').isNotNull())
  .groupBy('creator_id')
  .agg(F.count('content_id').alias('num_pieces'))
  .filter(F.col('num_pieces') >= 4)
  .select(F.col('creator_id'))
)
