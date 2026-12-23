import pyspark.sql.functions as F

user_transactions = (
  users
  .join(
    transactions,
    on='user_id',
    how="left"
  )
  .groupBy('user_id', 'account_status')
  .agg(F.sum(F.coalesce('total_amount', 0)).alias('total_spend'))
)

user_ad_impressions = (
  users
  .join(
    ad_impressions,
    on='user_id',
    how="left"
  )
  .groupBy('user_id', 'account_status')
  .agg(F.sum(F.coalesce('revenue', 0)).alias('ad_revenue'))
)

result = (
  users
  .join(
    user_transactions,
    on='user_id',
    how="left"
  )
  .join(
    user_ad_impressions,
    on='user_id',
    how="left"
  )
  .groupBy('account_status')
  .agg(F.avg(F.col('total_spend') + F.col('ad_revenue')).alias('avg_total_value'))
)
