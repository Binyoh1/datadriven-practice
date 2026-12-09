import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws = Window.rowsBetween(Window.unboundedPreceding, Window.unboundedFollowing)

result = (
  transactions
  .groupBy('user_id')
  .agg(
    F.sum('total_amount').alias('total')
  )
  .withColumn(
    'above_avg',
    F.col('total') - F.avg('total').over(ws)
  )
  .filter(F.col('above_avg') > 0)
  .sort(F.desc('total'))
)
