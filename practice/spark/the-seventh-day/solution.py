import pyspark.sql.functions as F

result = (
  users.filter(F.col('account_status') != "pending_verification")
  .join(
    page_views,
    on='user_id',
    how="left"
  )
  .groupBy(F.date_format(F.col('signup_date'), "yyyy-MM").alias('cohort_month'))
  .agg(
    F.count_distinct('user_id').alias('total_signups'),
    F.count_distinct(
      F.when(
        F.col('viewed_at') >= F.date_add(F.to_date('signup_date'), 7),
        F.col('user_id')
      )
    ).alias('retained_users')
  )
  .withColumn(
    'retention_pct',
    F.round(F.col('retained_users') * 100 / F.col('total_signups'), 1)
  )
  .orderBy(F.asc('cohort_month'))
)
