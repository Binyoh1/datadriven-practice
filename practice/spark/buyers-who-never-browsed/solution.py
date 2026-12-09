import pyspark.sql.functions as F

filtered_users = (
  users
  .join(
    page_views,
    on='user_id',
    how="left_anti"
  )
  .select(
    F.col('user_id'),
    F.col('username')
  )
)

result = (
  transactions
  .filter(F.year('transaction_date') == 2026)
  .join(
    filtered_users,
    on='user_id',
    how="inner"
  )
  .select(
    F.col('username'),
    F.col('total_amount')
  )
  .orderBy(F.asc('total_amount'))
)
