import pyspark.sql.functions as F

result = (
  ad_impressions
  .filter(F.col('user_id').isNotNull())
  .groupBy('ad_campaign')
  .agg(F.sum('revenue').alias('click_revenue'))
  .filter(F.col('click_revenue') > 5.0)
)
