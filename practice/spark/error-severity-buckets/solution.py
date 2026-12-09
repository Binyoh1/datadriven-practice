import pyspark.sql.functions as F

result = (
  err_tracks
  .filter(F.col('count').isNotNull())
  .select(
    F.col('err_type'),
    F.when(F.col('count') == 0, F.lit("NONE"))
      .when(F.col('count') <= 5, F.lit("LOW"))
      .when(F.col('count') <= 20, F.lit("MODERATE"))
      .when(F.col('count') <= 50, F.lit("HIGH"))
      .when(F.col('count') > 50, F.lit("CRITICAL"))
      .alias('severity_label')
  )
)
