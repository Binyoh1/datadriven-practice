import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_user_campaign = Window.partitionBy('user_id').orderBy(F.desc('total_revenue'))

result = (
  ad_impressions
  .filter(F.col('clicked'))
  .groupBy(
    F.col('user_id'),
    F.col('ad_campaign')
  )
  .agg(F.sum('revenue').alias('total_revenue'))
  .withColumn(
    'campaign_rank',
    F.rank().over(ws_user_campaign)
  )
  .filter(F.col('campaign_rank') == 1)
  .select(
    F.col('user_id'),
    F.col('ad_campaign')
  )
)
