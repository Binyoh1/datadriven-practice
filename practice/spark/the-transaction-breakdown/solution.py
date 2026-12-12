import pyspark.sql.functions as F

cut_off = F.lit("2026-09-17")
result = (
  transactions
  .agg(
    F.sum(F.when(F.col('transaction_date') >= F.date_add(cut_off, -30), 1))
      .alias('last_30'),
    F.sum(F.when(F.col('transaction_date') >= F.date_add(cut_off, -180), 1))
      .alias('last_180'),
    F.count('transaction_id').alias('all_time')
  )
)
