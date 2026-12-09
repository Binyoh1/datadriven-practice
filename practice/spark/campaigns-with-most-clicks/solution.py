import pyspark.sql.functions as F

result = (
  ad_impressions
  .filter(F.col('clicked') == True)
  .groupBy('ad_campaign')
  .agg(
    F.count('impression_id').alias('total_clicks'),
    F.max('revenue').alias('max_impression_revenue')
  )
  .orderBy(F.desc('total_clicks'))
)
