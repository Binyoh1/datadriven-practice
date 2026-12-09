import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_amount_tier = Window.orderBy(F.desc('amount'))

result = (
  cloud_costs
  .withColumn(
    'amount_tier',
    F.dense_rank().over(ws_amount_tier)
  )
  .filter(F.col('amount_tier') <= 5)
  .select(
    F.col('cost_id'),
    F.col('provider'),
    F.col('svc_name'),
    F.col('region'),
    F.col('amount'),
    F.col('acct_id'),
    F.col('bill_date')
  )
)
