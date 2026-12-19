import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_category_max = Window.partitionBy('category')

result = (
  products.alias('p')
  .withColumn(
    'max_cat_price',
    F.max('price').over(ws_category_max)
  )
  .select(
    F.col('category'),
    F.col('product_name'),
    F.col('price'),
  )
  .filter(F.col('price') == F.col('max_cat_price'))
  .orderBy(
    F.asc('category'),
    F.asc('product_name')
  )
)
