import pyspark.sql.functions as F

result = (
  user_sessions
  .groupBy('user_id')
  .agg(F.count('session_id').alias('session_count'))
  .groupBy('session_count')
  .agg(F.count('user_id').alias('user_count'))
  .orderBy(F.asc('session_count'))
)
