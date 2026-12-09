import pyspark.sql.functions as F

first_months = (
  event_data
  .filter(F.col('user_id').isNotNull())
  .groupBy('user_id')
  .agg(F.min(F.date_format(F.col('event_timestamp'), "yyyy-MM")).alias('first_month'))
)

active_months = (
  event_data
  .join(
    first_months,
    on='user_id',
    how="inner"
  )
  .select(
    F.date_format(F.col('event_timestamp'), "yyyy-MM").alias('month'),
    F.col('user_id'),
    F.col('first_month')
  )
  .distinct()
)

monthly_users = (
  active_months
  .groupBy('month')
  .agg(
    F.count('user_id').alias('total_users'),
    F.sum(F.when(F.col('month') == F.col('first_month'), 1).otherwise(0)).alias('new_users')
  )
)

result = (
  monthly_users
  .select(
    F.col('month'),
    (F.col('new_users') / F.col('total_users')).alias('new_user_ratio')
  )
  .withColumn(
    'returning_user_ratio',
    1 - F.col('new_user_ratio')
  )
)
