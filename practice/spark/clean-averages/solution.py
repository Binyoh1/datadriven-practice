import pyspark.sql.functions as F

result = (
  products
  .filter(F.col('rating').isNotNull())
  .groupBy('category')
  .agg(
    F.count('product_id').alias('rated_products'),
    F.round(F.avg('rating'), 1).alias('avg_rating')
  )
  .filter(F.col('rated_products') >= 3)
)
