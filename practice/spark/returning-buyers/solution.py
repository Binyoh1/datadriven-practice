import pyspark.sql.functions as F

result = (
  transactions.alias('t1')
  .join(
    transactions.alias('t2'),
    on=(
      (F.col('t1.user_id') == F.col('t2.user_id'))
      & (F.col('t1.transaction_date') < F.col('t2.transaction_date'))
      & (
        F.col('t2.transaction_date').between(
          F.date_add(F.col('t1.transaction_date'), 1),
          F.date_add(F.col('t1.transaction_date'), 7)
        )
      )
    )
  )
  .select(
    F.col('t1.user_id'),
    F.col('t1.transaction_date')
  )
  .distinct()
)
