import pyspark.sql.functions as F

result = (
  orders
  .filter(F.col('region').isNotNull())
  .groupBy('region')
  .agg(
    F.count('order_id').alias('order_count'),
    F.sum('profit').alias('total_profit'),
    F.avg('profit').alias('avg_profit')
  )
  .filter(F.col('avg_profit') > 740)
  .select(
    F.col('region'),
    F.col('order_count'),
    F.col('total_profit')
  )
)
