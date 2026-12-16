import pyspark.sql.functions as F

result = (
  products
  .filter(F.col('in_stock'))
  .groupBy('category')
  .agg(
    F.min('price').alias('min_price'),
    F.avg('rating').alias('avg_rating')
  )
  .filter(F.col('avg_rating') >= 3.0)
)
