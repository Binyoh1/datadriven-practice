import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_category = (
  Window.partitionBy('category')
  .orderBy(F.desc('product_revenue'))
)

result = (
  transactions
  .groupBy('product_id')
  .agg(F.sum('total_amount').alias('product_revenue'))
  .join(
    products,
    on='product_id',
    how="inner"
  )
  .withColumn(
    'category_rank',
    F.rank().over(ws_category)
  )
  .filter(F.col('category_rank') == 1)
  .select(
    F.col('category'),
    F.col('product_name'),
    F.col('product_revenue')
  )
)
