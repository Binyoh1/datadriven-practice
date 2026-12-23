import pyspark.sql.functions as F

result = (
  users
  .join(
    user_sessions,
    on='user_id',
    how="left"
  )
  .select(
    F.lower(F.trim('username')).alias('username'),
    F.col('account_status'),
    F.col('signup_date'),
    F.col('session_start')
  )
  .orderBy(
    F.asc('username'),
    F.asc('session_start')
  )
)
