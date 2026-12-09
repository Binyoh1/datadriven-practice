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
    F.count_distinct('user_id').alias('unique_buyers'),
    F.sum('total_amount').alias('total_revenue')
  )
  .filter(F.col('unique_buyers') >= 3)
  .orderBy(F.desc('total_revenue'))
)
