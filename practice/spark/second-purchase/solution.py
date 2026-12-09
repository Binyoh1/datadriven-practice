import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_user = Window.partitionBy('user_id').orderBy(F.asc('transaction_date'))

result = (
  transactions
  .withColumn(
    'transaction_rank',
    F.row_number().over(ws_user)
  )
  .filter(F.col('transaction_rank') == 2)
  .select(
    F.col('user_id'),
    F.col('total_amount'),
    F.col('transaction_date')
  )
)
