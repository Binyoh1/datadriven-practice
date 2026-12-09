import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_user_month = Window.partitionBy('user_id').orderBy(F.asc('month_num'))
ws_streak = Window.orderBy(F.desc('streak_length'))

user_months = (
  user_sessions
  .filter(
    F.col('session_start')
    .between(F.to_date(F.lit("2026-01-01")), F.to_date(F.lit("2026-06-30")))
  )
  .groupBy(
    F.col('user_id'),
    F.month('session_start').alias('month_num')
  )
  .agg(F.count('session_id').alias('session_count'))
)

user_streaks = (
  user_months
  .select(
    F.col('user_id'),
    (F.col('month_num') - F.row_number().over(ws_user_month)).alias('month_seq')
  )
  .groupBy(
    F.col('user_id'),
    F.col('month_seq')
  )
  .agg(F.count('*').alias('streak'))
)

result = (
  user_streaks
  .groupBy('user_id')
  .agg(F.max('streak').alias('streak_length'))
  .withColumn(
    'standing',
    F.dense_rank().over(ws_streak)
  )
)
