import pyspark.sql.functions as F

campaign_counts = (
  push_notifs
  .filter(F.col('campaign').isNotNull())
  .groupBy('campaign')
  .agg(F.coalesce(F.sum('opened'), 0).alias("open_count"))
 )

campaign_avg = campaign_counts.agg(F.avg('open_count').alias('campaign_avg'))
  
result = (
  campaign_counts
  .crossJoin(campaign_avg)
  .filter(F.col('open_count') > F.col('campaign_avg'))
  .select(
    F.col('campaign'),
    F.col('open_count')
  )
  .orderBy(F.desc('open_count'))
)
