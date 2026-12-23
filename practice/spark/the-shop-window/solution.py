import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_product = Window.partitionBy('product_id')
ws_category = Window.partitionBy('category')

result = (
  products
  .select(
    F.col('product_id'),
    F.col('product_name'),
    F.col('category')
  )
  .join(
    transactions
    .select(
      F.col('product_id'),
      F.col('total_amount')
    ),
    on='product_id',
    how="inner"
  )
  .select(
    F.col('product_name'),
    F.avg('total_amount').over(ws_product).alias('product_avg'),
    F.avg('total_amount').over(ws_category).alias('category_avg')
  )
  .filter(F.col('product_avg') > F.col('category_avg'))
  .distinct()
)
