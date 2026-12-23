import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_sessions = Window.rowsBetween(Window.unboundedPreceding, Window.unboundedFollowing)

result = (
  user_sessions
  .groupBy('user_id')
  .agg(F.count('session_id').alias('total_sessions'))
  .withColumn(
    'avg_sessions',
    F.avg('total_sessions').over(ws_sessions)
  )
  .filter(F.col('total_sessions') > F.col('avg_sessions'))
  .select(
    F.col('user_id'),
    F.col('total_sessions')
  )
  .orderBy(
    F.desc('total_sessions'),
    F.asc('user_id')
  )
)
