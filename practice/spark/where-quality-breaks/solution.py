import pyspark.sql.functions as F

result = (
  dq_checks
  .filter(F.col('passed') == False)
  .groupBy('tbl_name')
  .agg(
    F.count('check_id').alias('failed_checks'),
    F.count_distinct('rule').alias('distinct_rules'),
    F.avg('fail_pct').alias('avg_fail_pct')
  )
  .filter(F.col('avg_fail_pct') > 30)
  .orderBy(
    F.desc('avg_fail_pct'),
    F.asc('tbl_name')
  )
)
