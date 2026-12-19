import pyspark.sql.functions as F

result = (
  dq_checks
  .filter(
    (F.col('severity') == F.lit("low"))
    & (F.year('run_at') == 2026)
  )
  .agg(F.count('check_id').alias('low_severity_count'))
)
