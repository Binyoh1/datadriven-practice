import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_user_total = Window.partitionBy('user_id')

result = (
  users
  .join(
    transactions,
    on='user_id',
    how="inner"
  )
  .select(
    F.col('transaction_id'),
    F.col('username'),
    F.col('total_amount'),
    (F.col('total_amount') / F.sum('total_amount').over(ws_user_total))
      .alias('spend_share')
  )
)
