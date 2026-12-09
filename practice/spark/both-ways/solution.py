import pyspark.sql.functions as F

result = (
  transactions
  .filter(
    (
      (F.col('total_amount') > 0) 
      & F.col('transaction_date').between(F.lit("2026-04-01"), F.lit("2026-06-30"))
    )
    | (F.col('total_amount') < 0)
  )
  .groupBy('transaction_date')
  .agg(F.sum('total_amount').alias('net_revenue'))
  .orderBy(F.asc('transaction_date'))
)
