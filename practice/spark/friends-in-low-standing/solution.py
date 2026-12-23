import pyspark.sql.functions as F

result = (
  users
  .join(
    transactions,
    on='user_id',
    how="left"
  )
  .groupBy('account_status')
  .agg(
    F.count('transaction_id').alias('transaction_count'),
    F.count_distinct('user_id').alias('user_count'),
    F.sum('total_amount').alias('total_revenue')
  )
  .filter(F.col('transaction_count') > 50)
  .orderBy(F.desc('total_revenue'))
)
