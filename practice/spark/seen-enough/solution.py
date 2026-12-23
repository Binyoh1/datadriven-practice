import pyspark.sql.functions as F

result = (
  ad_impressions
  .groupBy('ad_campaign')
  .agg(
    F.count('impression_id').alias('impressions'),
    F.sum('revenue').alias('total_revenue'),
    F.round(100 * F.sum('clicked') / F.count('clicked'), 1).alias('ctr')
  )
  .filter(F.col('impressions') > 15)
  .sort(
    F.desc('ctr'),
    F.asc('ad_campaign')
  )
)
