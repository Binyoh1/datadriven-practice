import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_author = (
  Window
  .partitionBy('repo_name')
  .orderBy(F.asc('opened_at'), F.asc('review_id'))
)

mentor_reviews = (
  code_reviews
  .select(
    F.col('review_id').alias('earliest_review_id'),
    F.col('repo_name'),
    F.col('author').alias('most_tenured_author'),
    F.row_number().over(ws_author).alias('author_rank')
  )
  .filter(F.col('author_rank') == 1)
)

result = (
  code_reviews
  .join(
    mentor_reviews,
    on='repo_name',
    how="inner"
  )
  .select(
    F.col('review_id'),
    F.col('repo_name'),
    F.col('author'),
    F.col('most_tenured_author')
  )
  .orderBy(
    F.asc('repo_name'),
    F.asc('author'),
    F.asc('review_id')
  )
)
