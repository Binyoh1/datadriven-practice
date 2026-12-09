import pyspark.sql.functions as F

result = (
  transactions
  .filter(F.col('quantity') >= 2)
  .groupBy(
    F.col('user_id'),
    F.col('product_id')
  )
  .agg(F.sum('total_amount').alias('total_revenue'))
  .orderBy(
    F.asc('user_id'),
    F.desc('total_revenue')
  )
)
