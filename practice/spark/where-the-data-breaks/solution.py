import pyspark.sql.functions as F

result = (
  dq_checks
  .filter(not F.col('passed'))
  .groupBy('tbl_name')
  .agg(
    F.count('passed').alias('failing_checks'),
    F.sum(
      F.when(F.lower('severity').isin("high", "critical"), 1).otherwise(0)
    ).alias('high_severity_failures')
  )
  .orderBy(F.desc('failing_checks'))
)
