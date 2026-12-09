import pyspark.sql.functions as F

result = (
  content_items
  .select(
    F.lit(197).alias('user_id'),
    F.col('content_id'),
    F.col('duration_seconds')
  )
  .filter(
    F.col('duration_seconds') 
    <= (
      user_sessions
      .filter(F.col('user_id') == 197)
      .agg(F.avg('session_duration_sec'))
    )
  )
)
