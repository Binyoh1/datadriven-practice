import pyspark.sql.functions as F

result = (
  users
  .join(
    user_sessions,
    on='user_id',
    how="inner"
  )
  .filter(
    F.date_diff(F.col('session_start'), F.col('signup_date')).between(0, 365)
  )
  .groupBy(
    F.col('user_id'),
    F.col('signup_date')
  )
  .agg(F.count('session_id').alias('session_count'))
  .filter(F.col('session_count') >= 2)
  .orderBy(F.asc('user_id'))
)
