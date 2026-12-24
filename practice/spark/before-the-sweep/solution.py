import pyspark.sql.functions as F
from pyspark.sql.window import Window

valid_feat_flags = feat_flags.filter(F.col('rollout').isNotNull())
vote_fractions = (
  valid_feat_flags
  .groupBy('owner')
  .agg((1 / F.count('flag_id')).alias('vote_fraction'))
)

ws_votes = Window.orderBy(F.desc('effective_votes'))

result = (
  valid_feat_flags
  .join(
    vote_fractions,
    on='owner',
    how="inner"
  )
  .groupBy('flag_name')
  .agg(F.sum('vote_fraction').alias('effective_votes'))
  .withColumn(
    'pct_of_leader',
    F.col('effective_votes') * 100 / F.max('effective_votes').over(ws_votes)
  )
)
