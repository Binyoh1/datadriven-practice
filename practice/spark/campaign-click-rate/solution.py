import pyspark.sql.functions as F

result = (
  page_views.select(F.col('user_id')).distinct()
  .join(
    ad_impressions,
    on='user_id',
    how="inner"
  )
  .groupBy('ad_campaign')
  .agg(
    F.round(
      F.sum(F.when(F.col('clicked'), 1).otherwise(0)) * 100 
      / F.count('impression_id'),
      2
    ).alias('clicked_pct')
  )
  .orderBy(
    F.desc('clicked_pct'),
    F.asc('ad_campaign')
  )
)
