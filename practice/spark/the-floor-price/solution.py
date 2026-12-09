import pyspark.sql.functions as F

result = (
  cloud_costs
  .filter(F.col('acct_id').isNotNull())
  .groupBy(F.upper('provider').alias('provider'))
  .agg(F.max('amount').alias('max_amount'))
)
