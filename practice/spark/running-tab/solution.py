import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_user_spend = Window.partitionBy('user_id').orderBy(F.asc('transaction_date'))

result = (
  transactions
  .select(
    F.col('user_id'),
    F.col('transaction_date'),
    F.col('total_amount'),
    F.sum('total_amount').over(ws_user_spend).alias('cumulative_spend')
  )
)
