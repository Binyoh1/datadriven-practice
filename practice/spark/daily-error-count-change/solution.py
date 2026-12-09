import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_error_date = Window.orderBy(F.asc('error_date'))

result = (
  err_tracks
  .groupBy(F.date_format(F.col('first_at'), "yyyy-MM-dd").alias('error_date'))
  .agg(F.count('err_id').alias('error_count'))
  .withColumns({
    'prev_count': F.lag(F.col('error_count'), 1).over(ws_error_date),
    'day_over_day_change': (
      F.col('error_count') - F.lag(F.col('error_count'), 1).over(ws_error_date)
    )
  })
)
