import pyspark.sql.functions as F

result = (
  employee_metrics
  .groupBy(
    F.col('department'),
    F.col('fiscal_year')
  )
  .agg(F.avg('metric_value').alias('avg_metric_value'))
  .orderBy(
    F.asc('department'),
    F.asc('fiscal_year')
  )
)
