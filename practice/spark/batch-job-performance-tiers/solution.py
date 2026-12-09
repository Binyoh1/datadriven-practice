import pyspark.sql.functions as F

result = (
  batch_jobs
  .groupBy('job_name')
  .agg(F.sum('rows_done').alias('total_rows'))
  .withColumn(
    'performance_tier',
    F.when(F.col('total_rows') >= 700000000, F.lit("Outstanding"))
      .when(F.col('total_rows') >= 350000000, F.lit("Satisfactory"))
      .when(F.col('total_rows') >= 200000000, F.lit("Unsatisfactory"))
      .otherwise(F.lit("Poor"))
  )
)
