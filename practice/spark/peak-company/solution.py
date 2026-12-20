import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_live_count = (
  Window.orderBy(F.asc('event_date'))
  .rowsBetween(Window.unboundedPreceding, Window.currentRow)
 )

ws_peak_rank = (
  Window.partitionBy('token_id')
  .orderBy(
    F.desc('live_count'),
    F.asc('event_date')
  )
)

live_tokens = (
  api_tokens
  .filter(
    (F.col('issued') < F.col('expires'))
    | (F.col('expires').isNull())
  )
  .select(
    F.col('token_id'),
    F.col('issued'),
    F.col('expires')
  )
)

live_counts = (
  live_tokens
  .select(
    F.col('issued').alias('event_date'),
    F.lit(1).alias('is_live')
  )
  .union(
    live_tokens
    .filter(F.col('expires').isNotNull())
    .select(
      F.col('expires').alias('event_date'),
      F.lit(-1).alias('is_live')
    )
  )
  .groupBy('event_date')
  .agg(F.sum('is_live').alias('daily_count'))
  .withColumn(
    'live_count',
    F.sum('daily_count').over(ws_live_count)
  )
)

result = (
  live_tokens
  .join(
    live_counts,
    on=(
      (F.col('issued') <= F.col('event_date'))
      & (
        (F.col('expires').isNull())
        | (F.col('expires') > F.col('event_date'))
      ) 
    ),
    how="inner" 
  )
  .withColumn(
    'peak_rank',
    F.row_number().over(ws_peak_rank)
  )
  .filter(F.col('peak_rank') == 1)
  .select(
    F.col('token_id'),
    F.col('live_count').alias('peak_concurrent'),
    F.col('event_date').alias('peak_date')
  )
)
