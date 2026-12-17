import pyspark.sql.functions as F

result = (
  search_queries
  .filter(F.col('clicked_result').isNotNull())
  .groupBy(F.char_length('search_term').alias('term_length'))
  .agg(
    F.count('query_id').alias('query_count'),
    F.sum(F.when(F.col('clicked_result') == 1, 1).otherwise(0))
      .alias('top_click_count')
  )
)
