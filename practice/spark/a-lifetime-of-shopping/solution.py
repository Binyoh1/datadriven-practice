import pyspark.sql.functions as F

result = (
  users
  .join(
    transactions,
    on='user_id',
    how="inner"
  )
  .groupBy('username')
  .agg(
    F.min('transaction_date').alias('first_purchase'),
    F.max('transaction_date').alias('latest_purchase'),
    F.round(F.sum('total_amount'), 2).alias('lifetime_spend')
  )
  .orderBy(F.asc('username'))
)
