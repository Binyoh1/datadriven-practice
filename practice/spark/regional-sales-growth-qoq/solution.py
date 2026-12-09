import pyspark.sql.functions as F

result = (
  transactions
  .groupBy(F.col('user_id').alias('region'))
  .agg(
    F.sum(F.when(F.month('transaction_date').between(7, 9), F.col('total_amount')))
      .alias('q3_sales'),
    F.sum(F.when(F.month('transaction_date').between(10, 12), F.col('total_amount')))
      .alias('q4_sales')
  )
  .filter(
    (F.col('q3_sales').isNotNull()) & (F.col('q4_sales').isNotNull())
  )
  .select(
    F.col('region'),
    ((F.col('q4_sales') - F.col('q3_sales')) * 100 / F.col('q3_sales')).cast("int")
      .alias('growth_pct')
  )
)
