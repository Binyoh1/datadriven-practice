import pyspark.sql.functions as F

result = (
  transactions
  .filter(F.date_format(F.col('transaction_date'), "yyyy") == "2026")
  .groupBy('user_id')
  .agg(F.sum('total_amount').alias('total_spent'))
  .orderBy(F.desc('total_spent'))
)
