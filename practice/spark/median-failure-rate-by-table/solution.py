import pyspark.sql.functions as F

result = (
  dq_checks
  .filter(F.col('fail_pct').isNotNull())
  .groupBy('tbl_name')
  .agg(F.percentile(F.col('fail_pct'), F.lit(0.5), F.lit(1)).alias('median_fail_pct'))
)
