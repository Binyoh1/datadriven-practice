import pyspark.sql.functions as F

result = (
  ad_impressions
  .groupBy('ad_campaign')
  .agg(F.sum('revenue').alias('total_revenue'))
)
