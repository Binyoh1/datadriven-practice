import pyspark.sql.functions as F

result = (
  user_sessions
  .filter(
    (F.col('session_duration_sec') < 100)
    & (F.year(F.col('session_start').cast('date')) == 2026)
  )
  .select(
    'session_id',
    'user_id',
    'session_duration_sec'
  )  
)
