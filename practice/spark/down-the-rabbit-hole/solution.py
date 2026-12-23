import pyspark.sql.functions as F

result = (
  users
  .filter(F.col('account_status') == "active")
  .join(
    user_sessions,
    on='user_id',
    how="inner"
  )
  .groupBy(
    F.col('user_id'),
    F.col('username')
  )
  .agg(
    F.count('session_id').alias('session_count'),
    F.sum('pages_viewed').alias('total_pages'),
    F.avg('pages_viewed').alias('avg_pages')
  )
  .filter(
    (F.col('session_count') >= 3) 
    & (F.col('avg_pages') >= 25)
  )
  .select(
    F.col('user_id'),
    F.col('username'),
    F.col('session_count'),
    F.col('total_pages')
  )
  .orderBy(F.desc('total_pages'))
)
