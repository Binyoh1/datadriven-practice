import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_product_rank = Window.partitionBy('category').orderBy(F.desc('price'))

result = (
  products.alias('p')
  .withColumn(
    'product_rank',
    F.rank().over(ws_product_rank)
  )
  .select(
    F.col('category'),
    F.col('product_name'),
    F.col('price'),
  )
  .filter(F.col('product_rank') == 1)
  .orderBy(
    F.asc('category'),
    F.asc('product_name')
  )
)
