import pyspark.sql.functions as F

result = (
  ad_impressions
  .groupBy('ad_campaign')
  .agg(
    F.count('impression_id').alias('total_impressions'),
    F.round(
      F.sum(F.when(F.col('clicked') == 1, 1)) * 100 / F.count('impression_id'),
      2
    ).alias('clicked_pct'),
    F.round(
      F.sum(F.when(F.col('clicked') == 0, 1)) * 100 / F.count('impression_id'),
      2
    ).alias('not_clicked_pct')
  )
  .orderBy(F.asc('ad_campaign'))
)
