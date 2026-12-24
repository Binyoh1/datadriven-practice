import pyspark.sql.functions as F

result = (
  data_pipes
  .filter(F.lower('status').isin("success", "running", "failed"))
  .select(
    F.col('pipe_name'),
    F.lower('status').alias('status'),
    (F.col('rows_in') - F.col('rows_out')).alias('overhead')
  )
  .groupBy('pipe_name')
  .agg(
    F.avg('overhead').alias('avg_overhead'),
    F.avg(F.when(F.col('status') == "failed", F.col('overhead')))
      .alias('avg_failed_overhead')
  )
)
