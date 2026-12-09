import pyspark.sql.functions as F

pipe_summary = (
  data_pipes
  .filter(
    (F.col('dur_secs').isNotNull())
    & (F.col('rows_in').isNotNull())
    & (F.col('rows_out').isNotNull())
  )
  .groupBy('pipe_name')
  .agg(
    F.avg('dur_secs').alias('avg_duration'),
    F.avg(F.col('rows_out') - (F.col('rows_in') * F.lit(0.1))).alias('avg_net_output')
  )
)

correlation_stats = (
  pipe_summary
  .agg(
    F.count('*').alias('n'),
    F.sum(F.col('avg_duration') * F.col('avg_net_output')).alias('sum_xy'),
    F.sum('avg_duration').alias('sum_x'),
    F.sum('avg_net_output').alias('sum_y'),
    F.sum(F.pow(F.col('avg_duration'), 2)).alias('sum_x2'),
    F.sum(F.pow(F.col('avg_net_output'), 2)).alias('sum_y2')
  )
)

result = (
  correlation_stats
  .agg(
    F.round(
      (F.col('n') * F.col('sum_xy') - F.col('sum_x') * F.col('sum_y'))
      / F.nullif(F.sqrt(
        (F.col('n') * F.col('sum_x2') - F.pow(F.col('sum_x'), 2))
        * (F.col('n') * F.col('sum_y2') - F.power(F.col('sum_y'), 2))
      ), 0),
      2
    ).alias('correlation')
  )
)
