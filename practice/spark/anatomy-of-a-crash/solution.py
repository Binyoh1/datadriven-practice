import pyspark.sql.functions as F

result = (
  err_tracks
  .groupBy(
    F.when(F.lower('err_type').contains("memory"), "memory")
      .when(F.lower('err_type').contains("timeout"), "timeout")
      .otherwise("other")
      .alias('error_category')
  )
  .agg(F.count(F.lower('err_type')).alias('track_count'))
)
