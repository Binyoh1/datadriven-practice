import pyspark.sql.functions as F

result = (
  users
  .join(
    ad_impressions.filter(F.col('clicked')),
    on='user_id',
    how="inner"
  )
  .groupBy('username')
  .agg(F.sum('revenue').alias('total_revenue'))
  .orderBy(F.desc('total_revenue'))
)
