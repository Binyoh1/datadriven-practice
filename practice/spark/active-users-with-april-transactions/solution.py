import pyspark.sql.functions as F

active_users = (
  users
  .filter(F.col('account_status') == "active")
  .select(F.col('user_id'))
)

april_2026_transactions = (
  transactions
  .filter(
    F.date_format(F.col('transaction_date'), "yyyy-MM") == "2026-04"
  )
)

result = (
  active_users
  .join(
    april_2026_transactions,
    on='user_id',
    how="inner"
  )
  .agg(
    F.count_distinct(F.col('user_id'))
    .alias('active_users_with_transactions')
  )
)
