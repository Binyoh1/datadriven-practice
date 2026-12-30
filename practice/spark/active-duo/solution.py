import pyspark.sql.functions as F

result = (
  users
  .join(
    transactions,
    on='user_id',
    how="inner"
  )
  .join(
    user_sessions,
    on='user_id',
    how="inner"
  )
  .select(F.col('username'))
  .distinct()
  .orderBy(F.asc('username'))
)
