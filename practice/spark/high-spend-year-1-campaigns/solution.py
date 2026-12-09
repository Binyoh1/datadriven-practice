import pyspark.sql.functions as F

result = (
  ad_impressions
  .groupBy(
    'ad_campaign', 
    F.date_part('year', F.col('impression_time')
      .cast('date')).alias('impression_year')
  )
  .agg(
    F.count_distinct('user_id').alias('unique_users'),
    F.sum('revenue').alias('total_revenue')
  )
  .filter(F.col('total_revenue') > 5)
  .select(
    F.col('ad_campaign'),
    F.col('impression_year'),
    F.col('unique_users')
  )
)
