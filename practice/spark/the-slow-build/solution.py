import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_monthly_avg = (
  Window.orderBy(F.asc('month'))
  .rowsBetween(Window.unboundedPreceding, Window.currentRow)
)

result = (
  transactions
  .filter(F.year('transaction_date') == 2026)
  .groupBy(F.date_format(F.col('transaction_date'), F.lit("yyyy-MM")).alias('month'))
  .agg(F.sum('total_amount').alias('monthly_revenue'))
  .withColumn(
    'cumulative_avg',
    F.avg('monthly_revenue').over(ws_monthly_avg).cast("int")
  )
)
