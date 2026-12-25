import pyspark.sql.functions as F

non_transacting = (
  user_sessions
  .filter(F.col('device_id').isNotNull())
  .join(
    transactions,
    on='user_id',
    how="left_anti"
  )
  .groupBy(
    F.date_format(F.col('session_start'), F.lit("yyyy-MM")).alias('session_month')
  )
  .agg(F.count_distinct('user_id').alias('non_converting_users'))
  .orderBy(
    F.desc('non_converting_users'),
    F.asc('session_month')
  )
  .limit(1)
)
