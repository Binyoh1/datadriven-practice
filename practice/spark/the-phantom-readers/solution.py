import pyspark.sql.functions as F

user_views = (
  page_views
  .filter(F.col('viewed_at') >= F.date_add(F.current_date(), -60))
  .groupBy('user_id')
  .agg(F.count('view_id').alias('total_views'))
  .filter(F.col('total_views') > 10)
)

user_no_transactions = (
  users
  .join(
    transactions,
    on='user_id',
    how="left_anti"
  )
)

result = (
  user_views
  .join(
    user_no_transactions,
    on='user_id',
    how="inner"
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
