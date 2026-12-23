import pyspark.sql.functions as F

result = (
  users
  .select(
    F.col('user_id'),
    F.col('username'),
    F.col('email')
  )
  .join(
    api_calls
    .filter(F.col('endpoint').contains("auth"))
    .select(
      F.col('call_id'),
      F.col('endpoint'),
      F.col('user_id')
    ),
    on='user_id',
    how="inner"
  )
  .select(
    F.col('user_id'),
    F.col('username'),
    F.col('email'),
    F.col('call_id'),
    F.col('endpoint')
  )
  .sort(
    F.asc('user_id'),
    F.asc('call_id')
  )
)
