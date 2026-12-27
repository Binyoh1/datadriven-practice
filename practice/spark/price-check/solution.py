import pyspark.sql.functions as F

result = (
  products
  .filter(F.col('price').isNull())
  .groupBy('category')
  .agg(
    F.count('product_id').alias("unpriced_products"),
    F.avg('rating').alias('avg_rating')
  )
)
