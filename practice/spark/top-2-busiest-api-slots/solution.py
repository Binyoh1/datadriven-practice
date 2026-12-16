import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_failure_rank = Window.orderBy(F.desc('failures_per_hour'))

result = (
  api_calls
  .filter(F.col('err_msg').isNotNull())
  .groupBy(
    F.col('status'),
    F.when(F.hour('call_time') < 12, F.lit("Morning"))
      .when(F.hour('call_time') <= 15, F.lit("Early Afternoon"))
      .otherwise(F.lit("Late Afternoon"))
      .alias('time_segment')
  )
  .agg(
    F.count('call_id').alias('call_count'),
  )
  .withColumn(
    'failures_per_hour',
    F.col('call_count')
    / (
      F.when(F.col('time_segment') == F.lit("Morning"), 12)
        .when(F.col('time_segment') == F.lit("Early Afternoon"), 4)
        .otherwise(8)
    )
  )
  .withColumn(
    'failure_rank',
    F.dense_rank().over(ws_failure_rank)
  )
  .filter(F.col('failure_rank') <= 4)
  .select(
    F.col('status'),
    F.col('time_segment'),
    F.col('call_count'),
    F.col('failures_per_hour')
  )
)
