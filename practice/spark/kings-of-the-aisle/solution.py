import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_category = (
  Window.partitionBy('category')
  .orderBy(F.desc('total_revenue'))
)

result = (
  transactions
  .filter(F.year('transaction_date') == 2026)
  .groupBy('product_id')
  .agg(F.sum('total_amount').alias('total_revenue'))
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
    F.col('total_revenue')
  )
  .orderBy(F.desc('total_revenue'))
)
