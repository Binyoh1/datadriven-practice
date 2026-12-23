import pyspark.sql.functions as F

daily = (
  chat_msgs
  .groupBy(F.to_date('sent_at').alias('send_date'))
  .agg(
    (
      F.sum(F.when(F.col('edited') == True, 1)) 
      / F.count('msg_id')
    ).alias('pct_edited')
  )
)

result = (
  chat_msgs
  .withColumn(
    'send_date',
    F.to_date('sent_at')
  )
  .join(
    daily,
    on='send_date',
    how="inner"
  )
  .filter(F.col('pct_edited') > 0.5)
  .select(
    F.col('msg_id'),
    F.col('channel'),
    F.col('sender_id'),
    F.col('content'),
    F.col('msg_type'),
    F.col('sent_at'),
    F.col('edited'),
    F.col('reply_to')
  )
)
