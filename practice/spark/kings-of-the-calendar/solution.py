import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_product_rank = Window.partitionBy('month').orderBy(F.desc('total_quantity'))

result = (
  products
  .filter(F.col('in_stock'))
  .join(
    transactions,
    on='product_id',
    how="inner"
  )
  .groupBy(
    F.date_format(F.col('transaction_date'), F.lit("yyyy-MM")).alias('month'),
    F.col('product_name')
  )
  .agg(F.sum('quantity').alias('total_quantity'))
  .withColumn(
    'product_rank',
    F.dense_rank().over(ws_product_rank)
  )
  .filter(F.col('product_rank') <= 3)
)
