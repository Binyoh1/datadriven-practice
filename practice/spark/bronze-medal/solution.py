import pyspark.sql.functions as F
from pyspark.sql import Window

ws = Window.orderBy(F.desc('amount'))
result = (
  cloud_costs
  .filter(F.col('amount').isNotNull())
  .groupBy('amount')
  .agg(F.count('cost_id').alias('cost_count'))
  .sort(
    F.desc('cost_count'),
    F.desc('amount')
  )
  .select(F.col('amount'))
  .limit(3)
  
)
