import pyspark.sql.functions as F

result = (
  chat_msgs
  .join(
    ad_impressions,
    on=(F.col('sender_id') == F.col('user_id')),
    how="inner"
  )
  .groupBy('channel')
  .agg(F.count('impression_id').alias('impression_count'))
  .orderBy(F.desc('impression_count'))
)
