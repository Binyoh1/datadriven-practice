import pyspark.sql.functions as F

scope_dates = (
  api_tokens
  .filter(F.col('expires').isNull())
  .groupBy('scope')
  .agg(
    F.min('issued').alias('earliest'),
    F.max('issued').alias('latest')
  )
  .withColumn(
    'day_spread',
    F.date_diff(F.col('latest'), F.col('earliest'))
  )
)

result = (
  scope_dates
  .join(
    api_tokens,
    on='scope',
    how="inner"
  )
  .groupBy(
    F.col('scope'),
    F.col('day_spread')
  )
  .agg(
    F.count(
      F.when(F.col('issued') == F.col('earliest'), F.col('token_id'))
    ).alias('tokens_at_earliest'),
    F.count(
    F.when(F.col('issued') == F.col('latest'), F.col('token_id'))
    ).alias('tokens_at_latest')
  )
  .orderBy(F.desc('day_spread'))
)
