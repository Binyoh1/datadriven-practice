import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_product = Window.orderBy(F.desc('price'))

result = (
  products
  .filter(
    (F.col('in_stock') == 1)
    & (F.col('category') == F.lit("Electronics"))
  )
  .select(
    F.col('product_name'),
    F.col('price'),
    F.dense_rank().over(ws_product).alias('price_rank')
  )
  .filter(F.col('price_rank') <= 5)
  .select(
    F.col('product_name'),
    F.col('price')
  )
)
