import pyspark.sql.functions as F

result = (
  users
  .filter(
    (F.col('account_status') == F.lit("pending_verification"))
    & (F.year('signup_date') == 2025)
  )
  .groupBy('age_bucket')
  .agg(F.count('user_id').alias('user_count'))
  .filter(F.col('user_count') > 4)
)
