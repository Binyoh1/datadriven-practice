import pyspark.sql.functions as F

result = (
  ci_builds
  .groupBy('repo_name')
  .agg(
    F.sum(
      F.when(F.col('status') == "success", 1).otherwise(0)
    )
      .alias('success_count'),
    F.sum(
      F.when(F.col('status') == "failure", 1).otherwise(0)
    )
      .alias('failure_count'),
    F.avg('dur_secs').alias('avg_duration')
  )
)
