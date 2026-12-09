import pyspark.sql.functions as F

result = (
  ci_builds
  .groupBy('trigger')
  .agg(
    F.count('build_id').alias('total_builds'),
    (
      F.sum(F.when(F.col('status') == "success", 1)) 
      / F.count('build_id')
    ).alias('success_rate')
  )
)
