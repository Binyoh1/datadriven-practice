import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_rank = (
  Window
  .partitionBy('server_name', 'message')
  .orderBy(F.asc('log_timestamp'))
)
ws_newest = (
  Window
  .rowsBetween(
    Window.unboundedPreceding,
    Window.unboundedFollowing
  )
)

result = (
  server_logs
  .withColumns({
    'log_rank': F.row_number().over(ws_rank),
    'newest_entry': F.max(F.col('log_timestamp').cast("timestamp")).over(ws_newest)
  })
  .filter(
    (F.col('log_rank') == 1)
    & (F.date_diff(F.col('newest_entry'), F.to_timestamp('log_timestamp')) <= 90)
  )
)
