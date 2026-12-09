import pyspark.sql.functions as F

result = (
  cloud_costs
  .filter(F.col('acct_id').isNotNull())
  .groupBy(
    F.col('svc_name'),
    F.date_format(F.col('bill_date'), "yyyy-MM").alias('month')
  )
  .agg(F.sum('amount').alias('total_amount'))
  .groupBy('month')
  .agg(
    (
      F.sum(F.when(F.col('total_amount') >= 100, 1).otherwise(0))
    * 100 / F.count('svc_name')
    ).cast("int").alias('pct_hitting_threshold')
  )
)
