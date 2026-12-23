import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_cat_asc = Window.orderBy(F.asc('total_revenue'))
ws_cat_desc = Window.orderBy(F.desc('total_revenue'))

result = (
  products
  .join(
    transactions.filter(F.year('transaction_date') == 2026),
    on='product_id',
    how="inner"
  )
  .groupBy('category')
  .agg(F.sum('total_amount').alias('total_revenue'))
  .withColumns({
    'cat_rank_desc': F.dense_rank().over(ws_cat_desc),
    'cat_rank_asc': F.dense_rank().over(ws_cat_asc)
  })
  .filter(
    (F.col('cat_rank_desc') <= 3)
    | (F.col('cat_rank_asc') <= 3)
  )
  .select(
    F.col('category'),
    F.col('total_revenue')
  )
)
