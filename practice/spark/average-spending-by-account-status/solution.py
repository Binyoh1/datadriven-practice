import pyspark.sql.functions as F

result = (
  users
  .select(
    F.col('user_id'),
    F.col('account_status'),
  )
  .join(
    transactions
    .select(
      F.col('transaction_id'),
      F.col('user_id'),
      F.col('total_amount')
    ),
    on='user_id',
    how="inner"
  )
  .groupBy('user_id', 'account_status')
  .agg(F.sum('total_amount').alias('total_spend'))
  .groupBy('account_status')
  .agg(F.avg('total_spend').alias('avg_total_spending'))
)
