import pyspark.sql.functions as F

result = (
  orders
  .filter(
    (F.col('region').isNotNull())
    & (F.col('status').isNotNull())
  )
  .groupBy(
    F.col('region'),
    F.col('status')
  )
  .agg(F.count('order_id').alias('order_count'))
  .filter(F.col('order_count') >= 3)
  .orderBy(F.desc('order_count'))
)
