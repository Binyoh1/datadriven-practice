import pyspark.sql.functions as F

result = (
  code_reviews.alias('cr1')
  .join(
    code_reviews.alias('cr2'),
    on=(
      (F.col('cr1.repo_name') == F.col('cr2.repo_name'))
      & (F.col('cr1.reviewer') < F.col('cr2.reviewer'))
    ),
    how="inner"
  )
  .select(
    F.col('cr1.repo_name'),
    F.col('cr1.reviewer').alias('first_engineer'),
    F.col('cr2.reviewer').alias('second_engineer')
  )
  .distinct()
)
