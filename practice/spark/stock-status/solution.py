import pyspark.sql.functions as F

result = (
  products
  .filter(F.col('price').isNotNull())
  .select(
    F.col('product_name'),
    F.col('category'),
    F.col('price'),
    F.when(F.col('in_stock') == 1, F.lit("In Stock"))
      .otherwise(F.lit("Out of Stock"))
      .alias('availability')
  )
  .orderBy(F.asc('product_name'))
)
