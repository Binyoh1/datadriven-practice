import pyspark.sql.functions as F

result = (
  cloud_costs
  .groupBy('region')
  .agg(F.min('amount').alias('min_cost'))
)
