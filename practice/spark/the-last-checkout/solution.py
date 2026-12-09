import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_user_transaction = Window.partitionBy('user_id')

result = (
  transactions
  .withColumn(
    'latest_transaction',
    F.max('transaction_date').over(ws_user_transaction)
  )
  .filter(F.col('transaction_date') == F.col('latest_transaction'))
  .groupBy(
    F.col('transaction_date'),
    F.col('user_id')
  )
  .agg(F.count('*').alias('purchase_count'))
  .orderBy(F.asc('transaction_date'))
)
