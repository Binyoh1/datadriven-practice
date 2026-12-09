import pyspark.sql.functions as F

result = (
  products.filter(F.col('in_stock'))
  .join(
    transactions,
    on='product_id',
    how="inner"
  )
  .groupBy('category')
  .agg(
    F.count_distinct('product_id').alias('products_sold'),
    F.sum('total_amount').alias('total_revenue')
  )
  .orderBy(F.desc('total_revenue'))
)
