import pyspark.sql.functions as F

valid_builds = (
  ci_builds
  .filter(F.col('status') == "success")
  .groupBy('repo_name')
  .agg(F.min('built_at').alias('first_success_at'))
)

result = (
  valid_builds
  .join(
    repo_commits,
    on=(
      (valid_builds.repo_name == repo_commits.repo_name) 
      & (valid_builds.first_success_at > repo_commits.commit_at)
    ),
    how="inner"
  )
  .groupBy('author')
  .agg(
    F.avg('added').alias('avg_lines_added'),
    F.avg('removed').alias('avg_lines_removed')
  )
  .orderBy(F.desc('avg_lines_added'))
)
