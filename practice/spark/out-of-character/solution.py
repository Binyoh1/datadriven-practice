import pyspark.sql.functions as F

regular_customers = (
  transactions
  .groupBy('user_id')
  .agg(
    F.count('transaction_id').alias('num_transactions'),
    F.min('total_amount').alias('low_amount'),
    F.max('total_amount').alias('high_amount')
  )
  .filter(F.col('num_transactions') > 12)
)

result = (
  users
  .join(
    regular_customers,
    on='user_id',
    how="inner"
  )
  .select(
    F.col('username'),
    F.col('low_amount'),
    F.col('high_amount'),
    F.round(
      (F.col('high_amount') - F.col('low_amount')) * 100 / F.col('high_amount'),
      1
    ).alias('spread_pct')
  )
  .orderBy(F.desc('spread_pct'))
)
