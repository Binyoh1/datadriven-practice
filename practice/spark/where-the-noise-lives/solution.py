import pyspark.sql.functions as F

result = (
  server_logs
  .groupBy(
    F.when(F.weekday('log_timestamp') == 0, F.lit("Monday"))
      .when(F.weekday('log_timestamp') == 1, F.lit("Tuesday"))
      .when(F.weekday('log_timestamp') == 2, F.lit("Wednesday"))
      .when(F.weekday('log_timestamp') == 3, F.lit("Thursday"))
      .when(F.weekday('log_timestamp') == 4, F.lit("Friday"))
      .when(F.weekday('log_timestamp') == 5, F.lit("Saturday"))
      .otherwise(F.lit("Sunday"))
      .alias('day_of_week')
  )
  .agg(F.count('log_id').alias('entry_count'))
)
