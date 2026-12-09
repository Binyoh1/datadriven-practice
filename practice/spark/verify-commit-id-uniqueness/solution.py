import pyspark.sql.functions as F

result = (
  repo_commits
  .agg(
    F.count('commit_id').alias('total_commits'),
    F.count_distinct(F.lower(F.trim('author'))).alias('distinct_authors')
  )
)
