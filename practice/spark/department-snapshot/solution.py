import pyspark.sql.functions as F

result = (
  employee_metrics
  .filter(F.col('metric_value').isNotNull())
  .groupBy('department')
  .agg(
    F.count('metric_id').alias('valid_readings'),
    F.min('metric_value').alias('min_metric'),
    F.max('metric_value').alias('max_metric'),
    F.avg('metric_value').alias('avg_metric'),
    (F.max('metric_value') - F.min('metric_value')).alias('spread')
  )
)
