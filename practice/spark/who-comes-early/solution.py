import pyspark.sql.functions as F

result = (
  users
  .filter(F.month('signup_date').between(1, 7))
  .groupBy(F.year('signup_date').alias('signup_year'))
  .agg(
    (F.count('user_id') / 7).alias('avg_monthly_signups')
  )
  .orderBy(F.asc('signup_year'))
)
