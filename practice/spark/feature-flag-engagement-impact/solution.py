import pyspark.sql.functions as F

result = (
  feat_flags
  .join(
    user_sessions,
    on=(
      (F.to_date('session_start') >= F.col('created'))
      & (F.to_date('session_start') < F.date_add(F.col('created'), 30))
    ),
    how="left"
  )
  .groupBy(
    F.col('flag_id'),
    F.col('flag_name'),
    F.replace(F.col('flag_name'), F.lit("_"), F.lit(" ")).alias('display_name'),
    F.col('enabled')
  )
  .agg(
    F.count('session_id').alias('launch_window_sessions')
  )
  .orderBy(F.asc('flag_name'))
  .select(
    F.col('flag_name'),
    F.col('display_name'),
    F.col('enabled'),
    F.col('launch_window_sessions')
  )
)
