import pyspark.sql.functions as F

result = (
  ad_impressions
  .groupBy(
    F.col('ad_campaign'),
    F.month('impression_time').alias('month')
  )
  .agg(F.coalesce(F.count_distinct('user_id'), 0).alias('unique_users'))
  .orderBy(
    F.asc('ad_campaign'),
    F.asc('month')
  )
)
