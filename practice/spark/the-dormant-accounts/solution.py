import pyspark.sql.functions as F

result = (
  users.filter(F.col('account_status') == F.lit("active"))
  .join(
    user_sessions,
    on='user_id',
    how="left"
  )
  .join(
    transactions,
    on='user_id',
    how="left"
  )
  .groupBy(
    F.col('username'),
    F.col('account_status')
  )
  .agg(
    F.max('session_start').alias('last_login'),
    F.coalesce(F.sum('total_amount'), F.lit(0)).alias('lifetime_spend')
  )
  .filter(
    (F.col('last_login').isNull())
    | (F.col('last_login') < F.date_add(F.current_timestamp(), F.lit(-90)))
  )
)
