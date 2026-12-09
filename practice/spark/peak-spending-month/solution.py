import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_spend = Window.orderBy(F.desc('total_spend'))

result = (
  cloud_costs
  .groupBy(F.date_format(F.col('bill_date'), "yyyy-MM").alias('billing_month'))
  .agg(F.sum('amount').alias('total_spend'))
  .withColumn(
    'spend_rank',
    F.row_number().over(ws_spend)
  )
  .filter(F.col('spend_rank') == 1)
  .select(
    F.col('billing_month'),
    F.col('total_spend')
  )
)
