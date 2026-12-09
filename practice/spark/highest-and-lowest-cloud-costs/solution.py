import pyspark.sql.functions as F

max_amount = cloud_costs.agg(F.max('amount').alias('max_amount'))
min_amount = cloud_costs.agg(F.min('amount').alias('min_amount'))

result = (
  cloud_costs
  .crossJoin(max_amount)
  .filter(F.col('amount') == F.col('max_amount'))
  .select(
    F.col('cost_id'),
    F.col('amount'),
    F.col('svc_name'),
    F.lit("Highest Cost").alias('cost_type')
  )
  .union(
    cloud_costs
    .crossJoin(min_amount)
    .filter(F.col('amount') == F.col('min_amount'))
    .select(
      F.col('cost_id'),
      F.col('amount'),
      F.col('svc_name'),
      F.lit("Lowest Cost").alias('cost_type')
    )
  )
)
