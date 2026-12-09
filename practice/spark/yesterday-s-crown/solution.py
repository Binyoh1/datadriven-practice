import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_svc_rank = Window.partitionBy('bill_day').orderBy(F.desc('total_amount'))
ws_day = Window.orderBy(F.asc('bill_day'))

svc_daily = (
  cloud_costs
  .filter(F.col('acct_id').isNotNull())
  .groupBy(
    F.col('bill_date').alias('bill_day'),
    F.col('svc_name')
  )
  .agg(F.sum('amount').alias('total_amount'))
  .withColumn(
    'svc_rank',
    F.rank().over(ws_svc_rank)
  )
)

daily_spend = (
  svc_daily
  .groupBy('bill_day')
  .agg(F.sum('total_amount').alias('day_total'))
)

result = (
  svc_daily
  .join(
    daily_spend,
    on='bill_day',
    how="inner"
  )
  .filter(F.col('svc_rank') == 1)
  .select(
    F.col('bill_day'),
    F.lag(F.col('svc_name'), 1).over(ws_day).alias('svc_name'),
    F.lag(F.col('total_amount'), 1).over(ws_day).alias('total_amount'),
    F.lag(F.col('day_total'), 1).over(ws_day).alias('prior_day_total')
  )
  .filter(F.col('svc_name').isNotNull())
)
