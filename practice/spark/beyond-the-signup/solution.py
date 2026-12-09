import pyspark.sql.functions as F

result = (
  user_sessions
  .filter(F.col('session_start') >= F.add_months(F.lit("2026-09-12"), -24))
  .groupBy(F.date_format(F.col('session_start'), "yyyy-MM").alias('month'))
  .agg(
    F.count('user_id').alias('session_count'),
    F.count_distinct('user_id').alias('active_users'),
    F.avg('session_duration_sec').alias('avg_duration_sec')
  )
  .filter(F.col('session_count') > F.col('active_users'))
  .select(
    F.col('month'),
    F.col('active_users'),
    F.col('avg_duration_sec')
  )
)
