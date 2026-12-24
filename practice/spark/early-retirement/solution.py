import pyspark.sql.functions as F

result = (
  ml_features
  .filter(F.col('avg_val').isNotNull())
  .groupBy('feat_name')
  .agg(
    F.sum(F.when(F.col('source') == F.lit("user_sessions"), 1))
      .alias('session_rows'),
    F.sum(F.when(F.col('source') == F.lit("page_views"), 1))
      .alias('page_rows'),
    F.max(F.when(F.col('source') == F.lit("user_sessions"), F.col('updated')))
      .alias('last_seen_session'),
    F.max(F.when(F.col('source') == F.lit("page_views"), F.col('updated')))
      .alias('last_seen_page')
  )
  .filter(
    (F.col('session_rows') > 0)
    & (F.col('page_rows') > 0)
  )
  .orderBy(F.asc('feat_name'))
)
