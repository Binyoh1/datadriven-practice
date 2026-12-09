import pyspark.sql.functions as F

valid_commits = (
  repo_commits
  .filter(F.nullif(F.trim('message'), F.lit("")).isNotNull())
  .select(
    F.col('author'),
    F.trim('message').alias('message'),
    F.char_length(F.trim('message')).alias('message_length')
  )
)
  
avg_message_length = (
  valid_commits
  .agg(F.avg('message_length').alias('avg_message_length'))
)
  
result = (
  valid_commits
  .crossJoin(
    avg_message_length
  )
  .filter(F.col('message_length') > F.col('avg_message_length'))
  .select(
    F.col('author'),
    F.col('message'),
    F.col('message_length')
  )
  .orderBy(F.desc('message_length'))
)
