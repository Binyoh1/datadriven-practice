import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_profit_rank = Window.orderBy(F.desc('total_profit'))

result = (
  orders
  .join(
    transactions,
    on=((F.col('order_id') % 100) == (F.col('transaction_id') % 100)),
    how="inner"
  )
  .groupBy(
    F.col('region'),
    F.month('transaction_date').alias('txn_month')
  )
  .agg(
    F.sum('profit').alias('total_profit')
  )
  .withColumn(
    'profit_rank',
    F.rank().over(ws_profit_rank)
  )
  .filter(F.col('profit_rank') == 1)
  .select(
    F.col('region'),
    F.col('txn_month'),
    F.col('total_profit')
  )
)
