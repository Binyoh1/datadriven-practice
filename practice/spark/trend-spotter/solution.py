import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_user_date = Window.partitionBy('user_id').orderBy(F.asc('transaction_date'))

result = (
  transactions
  .select(
    F.col('user_id'),
    F.col('total_amount'),
    F.col('transaction_date'),
    F.lag(F.col('total_amount'), 1).over(ws_user_date).alias('prev_amount')
  )
)
