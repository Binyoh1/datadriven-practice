import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_user_event = Window.partitionBy('user_id').orderBy(F.asc('event_ts'))

result = (
  app_event_deliveries
  .filter(F.col('user_id').isNotNull())
  .select(
    F.col('user_id'),
    F.col('event_name').alias('first_event'),
    F.row_number().over(ws_user_event).alias('event_rank')
  )
  .filter(F.col('event_rank') == 1)
  .select(
    F.col('user_id'),
    F.col('first_event')
  )
)
