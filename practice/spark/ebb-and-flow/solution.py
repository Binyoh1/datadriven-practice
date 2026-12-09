import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_monthly_lag = Window.orderBy(F.asc('month'))

result = (
  transactions
  .groupBy(F.date_format(F.col('transaction_date'), F.lit("yyyy-MM")).alias('month'))
  .agg(F.sum('total_amount').alias('revenue'))
  .withColumn(
    'pct_change',
    F.round(
      F.nullif(F.col('revenue') - F.lag(F.col('revenue'), 1).over(ws_monthly_lag), 0) 
      * 100 
      / F.nullif(F.lag(F.col('revenue'), 1).over(ws_monthly_lag), 0),
      2
    )
  )
)
