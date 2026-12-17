import pyspark.sql.functions as F

result = (
  orders
  .filter(F.col('region').isNotNull())
  .groupBy('region')
  .agg(
    F.round(
      F.avg(F.when(F.col('status') == F.lit("Completed"), 1).otherwise(0)) * 100, 
      2
    )
      .alias('completion_pct')
  )
  .orderBy(F.asc('region'))
)
