import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_commit_lag = Window.partitionBy('repo_name').orderBy('commit_at')
ws_repo_rank = (
  Window.partitionBy('repo_name')
  .orderBy(F.desc(F.col('commit_seconds') - F.col('prev_commit_seconds')))
)
ws_commit_count = Window.partitionBy('repo_name')
ws_silence_rank = Window.orderBy(F.desc('longest_silence'))

repo_dates = (
  repo_commits
  .select(
    F.col('repo_name'),
    F.to_timestamp('commit_at').cast("long").alias('commit_seconds'),
    F.lag(F.to_timestamp('commit_at').cast("long"), 1).over(ws_commit_lag)
      .alias('prev_commit_seconds')
  )
  .withColumns({
    'longest_silence': (
      (F.col('commit_seconds') - F.col('prev_commit_seconds')) 
      / 86400
    ),
    'repo_silence_rank': F.dense_rank().over(ws_repo_rank),
    'commit_count': F.count('*').over(ws_commit_count)
  })
  .filter(
    (F.col('repo_silence_rank') == 1)
    & (F.col('commit_count') > 32)
    )
  .select(
    F.col('repo_name'),
    F.col('longest_silence'),
    F.dense_rank().over(ws_silence_rank).alias('silence_rank')
  )
)
