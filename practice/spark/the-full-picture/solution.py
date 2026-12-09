import pyspark.sql.functions as F

total_payrolls = (
  employees
  .groupBy('department')
  .agg(F.sum('salary').alias('total_payroll'))
)

q1_metrics = (
  employee_metrics
  .filter(F.col('fiscal_quarter') == "Q1")
  .groupBy('department')
  .agg(F.sum('metric_value').alias('q1_metric_total'))
)

result = (
  total_payrolls
  .join(
    q1_metrics,
    on='department',
    how="left"
  )
  .withColumn(
    'q1_metric_total',
    F.coalesce(F.col('q1_metric_total'), 0)
  )
)
