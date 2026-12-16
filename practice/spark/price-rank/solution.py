import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_product_rank = Window.partitionBy('category').orderBy(F.desc('price'))

result = (
  products
  .filter(F.col('price').isNotNull())
  .select(
    F.col('product_name'),
    F.col('category'),
    F.col('price'),
    F.dense_rank().over(ws_product_rank).alias('position')
  )
)
