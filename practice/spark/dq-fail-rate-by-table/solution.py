import pyspark.sql.functions as F

result = (
  dq_checks
  .filter(F.col('fail_pct').isNotNull())
  .groupBy('tbl_name')
  .agg(F.avg('passed').alias('pass_pct'))
)
