import pyspark.sql.functions as F

result = (
  user_sessions
  .agg(
    (F.count('session_id') / F.count_distinct('user_id'))
      .alias('avg_sessions_per_user')
  )
)
