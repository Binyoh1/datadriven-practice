import pyspark.sql.functions as F

result = (
  employee_metrics
  .select(F.col('metric_value').alias('benchmark_value'))
  .distinct()
  .orderBy(F.desc('benchmark_value'))
  .limit(5)
)
