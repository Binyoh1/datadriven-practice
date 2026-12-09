import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_svc = Window.partitionBy('svc_name').orderBy(F.asc('bill_date'))

result = (
  cloud_costs
  .select(
    F.col('svc_name'),
    F.col('bill_date'),
    F.col('amount'),
    (
      F.col('amount') 
      - F.lag(F.col('amount'), 1).over(ws_svc)
    ).alias('price_change')
  )
)
