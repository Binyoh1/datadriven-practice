import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_category = Window.partitionBy('category')

result = (
  products
  .select(
    F.col('product_name'),
    F.col('category'),
    F.col('price'),
    F.avg('price').over(ws_category).alias('avg_price')
  )
  .filter(F.col('price') > F.col('avg_price'))
)
