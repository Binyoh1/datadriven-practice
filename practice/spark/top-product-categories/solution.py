import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_category = Window.orderBy(F.desc('txn_count'))

result = (
  products.filter(F.col('rating') >= 3.0)
  .join(
    transactions,
    on='product_id',
    how="inner"
  )
  .groupBy('category')
  .agg(F.count('transaction_id').alias('txn_count'))
  .withColumn(
    'rnk',
    F.dense_rank().over(ws_category)
  )
  .filter(F.col('rnk') <= 3)
)
