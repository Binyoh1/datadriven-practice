import pyspark.sql.functions as F

result = (
  data_pipes
  .filter(F.to_date('start_at') < F.lit("2026-05-01"))
  .select(F.to_date('start_at').alias('run_date'))
  .distinct()
)
