import pyspark.sql.functions as F

result = (
  users
  .join(
    event_data.filter(F.col('event_type').isin("open", "error", "crash")),
    on='user_id',
    how="inner"
  )
  .groupBy(
    F.to_date('event_timestamp').alias('event_date'),
    F.col('age_bucket').alias('region')
  )
  .agg((
    F.sum(F.when(F.col('event_type').isin("error", "crash"), 1).otherwise(0)) 
    / F.sum(F.when(F.col('event_type') == F.lit("open"), 1).otherwise(0))
  ).alias('error_rate'))
)
