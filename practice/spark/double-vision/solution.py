import pyspark.sql.functions as F

result = (
  users
  .filter(F.col('email').isNotNull())
  .groupBy('email')
  .agg(
    F.count('user_id').alias('occurrence_count'),
    F.min('signup_date').alias('earliest_signup'),
    F.max('signup_date').alias('latest_signup')
  )
  .filter(F.col('occurrence_count') > 1)
  .orderBy(F.desc('occurrence_count'))
)
