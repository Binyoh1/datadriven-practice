import pyspark.sql.functions as F

result = (
  page_views
  .filter(F.to_date('viewed_at').between(F.lit("2025-01-01"), F.lit("2025-12-28")))
  .groupBy('user_id')
  .agg(F.count('view_id').alias('total_views'))
)
