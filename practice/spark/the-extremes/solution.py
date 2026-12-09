import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_svc_top = Window.orderBy(F.asc('total_amount'))
ws_svc_bottom = Window.orderBy(F.desc('total_amount'))

result = (
  cloud_costs
  .filter(F.col('amount') > 0)
  .groupBy('svc_name')
  .agg(F.sum('amount').alias('total_amount'))
  .withColumns({
    'svc_rank_top': F.dense_rank().over(ws_svc_top),
    'svc_rank_bottom': F.dense_rank().over(ws_svc_bottom)
  })
  .filter(
    (F.col('svc_rank_top') <= 3)
    | (F.col('svc_rank_bottom') <= 3)
  )
  .select(
    F.col('svc_name'),
    F.col('total_amount')
  )
  .orderBy(F.asc('total_amount'))
)
