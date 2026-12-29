import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_avg_revenue = (
  Window.partitionBy('product_category')
  .orderBy(F.asc(F.unix_date('sale_date')))
  .rangeBetween(-6, Window.currentRow)
)

result = (
  store_sales_raw
  .filter(F.weekday('sale_date') <= 4)
  .groupBy(
    F.col('product_category'),
    F.col('sale_date')
  )
  .agg(F.sum('revenue').alias('daily_revenue'))
  .withColumn(
    'rolling_avg_revenue',
    F.avg('daily_revenue').over(ws_avg_revenue)
  )
)
