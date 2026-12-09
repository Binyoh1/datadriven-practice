import pyspark.sql.functions as F

result = (
  products
  .join(
    transactions,
    on='product_id',
    how="inner"
  )
  .groupBy('category')
  .agg(
    F.sum('total_amount').alias('total_revenue'),
    F.count('transaction_id').alias('transaction_count')
  )
  .orderBy(F.desc('total_revenue'))
)
