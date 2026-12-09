import pyspark.sql.functions as F

result = (
  users
  .filter(F.col('age_bucket').isNotNull())
  .join(
    ad_impressions,
    on='user_id',
    how="inner"
  )
  .groupBy('age_bucket')
  .agg(F.sum('revenue').alias('total_revenue'))
  .sort(F.desc('total_revenue'))
)
