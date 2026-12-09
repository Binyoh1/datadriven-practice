import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_revenue = Window.orderBy(F.desc('total_revenue'))

result = (
  products
  .join(
    transactions,
    on='product_id',
    how="inner"
  )
  .groupBy('product_name')
  .agg(F.sum('total_amount').alias('total_revenue'))
  .withColumn(
    'ranking',
    F.row_number().over(ws_revenue)
  )
  .filter(F.col('ranking') <= 5)
  .select(
    F.col('product_name'),
    F.col('total_revenue')
  )
)
