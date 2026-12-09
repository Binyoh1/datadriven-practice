import pyspark.sql.functions as F

result = (
  cloud_costs
  .groupBy(F.year(F.col('bill_date').cast("date")).alias('fiscal_year'))
  .agg(
    F.sum('amount').alias('total_spend'),
    F.count_distinct('svc_name').alias('service_count')
  )
 )
