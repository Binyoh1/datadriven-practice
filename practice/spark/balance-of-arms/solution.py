import pyspark.sql.functions as F

result = (
  experiments
  .groupBy('exp_name')
  .agg(
    F.count_distinct(
      F.when(F.col('variant') == F.lit("control"), F.col('user_id'))
    ).alias('control_users'),
    F.count_distinct(
      F.when(F.col('variant') != F.lit("control"), F.col('user_id'))
    ).alias('treatment_users'),
    F.count_distinct(
      F.when(F.col('variant') == F.lit("holdout"), F.col('user_id'))
    ).alias('holdout_users')
  )
  .withColumn(
    'treatment_to_control_ratio',
    F.when(F.col('control_users') == F.col('holdout_users'), F.lit(None))
      .otherwise(F.round(F.col('treatment_users') / F.col('control_users'), 3))
  )
  .select(
    F.col('exp_name'),
    F.col('control_users'),
    F.col('treatment_users'),
    F.col('treatment_to_control_ratio')
  )
)
