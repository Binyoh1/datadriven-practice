import pyspark.sql.functions as F

result = (
  search_queries
  .select(
    F.col('query_id'),
    F.when(F.col('clicked_result').isNull(), 1)
      .when(F.col('clicked_result') <= 3, 3)
      .otherwise(2)
      .alias('rating')
  )
)
