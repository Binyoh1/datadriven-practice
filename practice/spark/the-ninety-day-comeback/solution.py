import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_users = Window.rowsBetween(Window.unboundedPreceding, Window.unboundedFollowing)

first_sessions = (
  user_sessions
  .groupBy('user_id')
  .agg(
    F.min(F.to_date('session_start')).alias('first_session'),
    F.count_distinct('user_id').over(ws_users).alias('total_users')
  )
)

result = (
  first_sessions.alias('fs')
  .join(
    user_sessions.alias('us'),
    on=(
      (F.col('fs.user_id') == F.col('us.user_id'))
      & (F.col('fs.first_session') < F.to_date('us.session_start'))
      & (F.date_add(F.col('fs.first_session'), 90) >= F.to_date('us.session_start'))
    ),
    how="inner"
  )
  .agg(
    (F.count_distinct('fs.user_id') / F.min('fs.total_users'))
      .alias('retention_rate')
  )
)
