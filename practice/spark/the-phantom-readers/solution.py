import pyspark.sql.functions as F

result = (
  users
  .join(
    page_views.filter(F.col('viewed_at') >= F.date_add(F.current_date(), -60)),
    on='user_id',
    how="inner"
  )
  .groupBy(
    F.col('user_id'),
    F.col('username'),
    F.col('email')
  )
  .agg(F.count('view_id').alias('total_views'))
  .filter(F.col('total_views') > 10)
  .join(
    transactions,
    on='user_id',
    how="left_anti"
  )
  .select(
    F.col('user_id'),
    F.col('username'),
    F.col('email'),
    F.col('total_views')
  )
  .orderBy(
    F.desc('total_views'),
    F.asc('username')
  )
)
