import pyspark.sql.functions as F

repo_reviewers = (
  code_reviews
  .select(
    F.col('repo_name'),
    F.col('reviewer')
  )
  .distinct()
)

result = (
  repo_reviewers.alias('rr1')
  .join(
    repo_reviewers.alias('rr2'),
    on=(
      (F.col('rr1.repo_name') == F.col('rr2.repo_name'))
      & (F.col('rr1.reviewer') < F.col('rr2.reviewer'))
    ),
    how="inner"
  )
  .select(
    F.col('rr1.repo_name'),
    F.col('rr1.reviewer').alias('first_engineer'),
    F.col('rr2.reviewer').alias('second_engineer')
  )
)
