import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_campaign_avg = Window.rowsBetween(
  Window.unboundedPreceding, Window.unboundedFollowing
)

result = (
  push_notifs
  .filter(F.col('campaign').isNotNull())
  .groupBy('campaign')
  .agg(F.coalesce(F.sum('opened'), 0).alias("open_count"))
  .withColumn(
    'avg_count',
    F.avg('open_count').over(ws_campaign_avg)
  )
  .filter(F.col('open_count') > F.col('avg_count'))
  .select(
    F.col('campaign'),
    F.col('open_count')
  )
  .orderBy(F.desc('open_count'))
)
