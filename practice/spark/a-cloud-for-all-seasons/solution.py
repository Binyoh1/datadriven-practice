import pyspark.sql.functions as F

result = (
  cloud_costs
  .groupBy(F.upper('provider').alias('provider'))
  .agg(
    (
      F.avg(F.when(F.month('bill_date') == 7, F.col('amount'))) 
      - F.avg(F.when(F.month('bill_date') == 1, F.col('amount')))
    ).alias('amount_change')
  )
  .orderBy(F.asc('provider'))
)
