import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_product = Window.partitionBy('product_id').orderBy(F.asc('month'))

result = (
  transactions
  .filter(F.col('product_id').isNotNull())
  .select(
    F.col('product_id'),
    F.to_char(F.to_date(F.col('transaction_date')), F.lit("YYYY-MM")).alias('month'),
    F.col('total_amount'),
  )
  .groupBy('product_id', 'month')
  .agg(F.sum('total_amount').alias('monthly_total'))
  .withColumn(
    'cumulative_total',
    F.sum('monthly_total').over(ws_product)
  )
)
