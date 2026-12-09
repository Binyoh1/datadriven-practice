import pyspark.sql.functions as F

result = (
  dq_checks
  .filter(
    (F.year('run_at') == 2026)
    & (F.col('severity') == F.lit("low"))
  )
  .agg(F.count('check_id').alias('low_severity_count_2026'))
)
