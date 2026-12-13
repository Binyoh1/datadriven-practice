import pyspark.sql.functions as F

result = (
  data_pipes
  .filter(F.to_date('start_at') < F.lit("2026-05-01"))
  .groupBy(F.to_date('start_at').alias('run_date'))
  .agg(F.count('pipe_id').alias('run_count'))
  .filter(F.col('run_count') > 0)
  .select(F.col('run_date'))
)
