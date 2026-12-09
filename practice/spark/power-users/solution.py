import pyspark.sql.functions as F

session_counts = (
  user_sessions
  .groupBy('user_id')
  .agg(F.count('session_id').alias('session_count'))
  .filter(F.col('session_count') >= 3)
)

result = (
  users
  .join(
    session_counts,
    on='user_id',
    how="inner"
  )
  .select(
    F.col('username'),
    F.col('session_count')
  )
  .orderBy(
    F.desc('session_count'),
    F.asc('username')
  )
)
