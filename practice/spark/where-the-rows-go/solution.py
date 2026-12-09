import pyspark.sql.functions as F

result = (
  data_pipes
  .select(
    F.col('pipe_name'),
    F.col('start_at'),
    F.round(F.nullif(F.col('rows_out'), -1) / F.col('rows_in'), 4)
      .alias('throughput_ratio')
  )
  .orderBy(
    F.asc('pipe_name'),
    F.asc('start_at')
  )
)
