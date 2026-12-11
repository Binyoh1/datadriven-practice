import pyspark.sql.functions as F

user_sessions = (
  ml_features
  .filter(
    (F.col('avg_val').isNotNull()) 
    & (F.col('source') == F.lit("user_sessions"))
  )
  .groupBy('feat_name')
  .agg(
    F.count('feat_id').alias('session_rows'),
    F.max('updated').alias('last_seen_session')
  )
)

page_views = (
  ml_features
  .filter(
    (F.col('avg_val').isNotNull()) 
    & (F.col('source') == F.lit("page_views"))
  )
  .groupBy('feat_name')
  .agg(
    F.count('feat_id').alias('page_rows'),
    F.max('updated').alias('last_seen_page')
  )
)

result = (
  user_sessions
  .join(
    page_views,
    on='feat_name',
    how="inner"
  )
  .select(
    F.col('feat_name'),
    F.col('session_rows'),
    F.col('page_rows'),
    F.col('last_seen_session'),
    F.col('last_seen_page')
  )
  .orderBy(F.asc('feat_name'))
)
