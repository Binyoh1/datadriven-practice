import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_product_units = Window.orderBy(F.desc('units_sold'))

result = (
  products
  .join(
    transactions,
    on='product_id',
    how="inner"
  )
  .groupBy('product_name')
  .agg(
    F.count('transaction_id').alias('order_count'),
    F.sum('quantity').alias('units_sold')
  )
  .withColumn(
    'product_rank',
    F.rank().over(ws_product_units)
  )
  .filter(F.col('product_rank') == 1)
  .select(
    F.col('product_name'),
    F.col('order_count'),
    F.col('units_sold')
  )
)
