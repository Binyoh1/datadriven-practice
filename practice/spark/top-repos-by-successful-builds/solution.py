import pyspark.sql.functions as F

result = (
  ci_builds
  .filter(F.col('status') == F.lit("success"))
  .groupBy('repo_name')
  .agg(F.count('build_id').alias('success_count'))
  .orderBy(F.desc('success_count'))
)
