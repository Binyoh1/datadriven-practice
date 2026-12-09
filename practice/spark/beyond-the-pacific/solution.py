import pyspark.sql.functions as F

excluded_svc = (
  cloud_costs
  .filter(F.col('region') == F.lit("ap-southeast-1"))
  .select(F.col('svc_name'))
  .distinct()
)

result = (
  cloud_costs
  .filter(F.lower('provider').isin("aws", "gcp"))
  .join(
    excluded_svc,
    on='svc_name',
    how="left_anti"
  )
  .groupBy('svc_name')
  .agg(
    F.max('amount').alias('max_amount'),
    F.avg('amount').alias('avg_amount')
  )
  .filter(F.col('avg_amount') >= 800)
  .select(
    F.col('svc_name'),
    F.col('max_amount')
  )
)
