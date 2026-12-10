import pyspark.sql.functions as F

result = (
  chat_msgs.filter(F.col('channel') == F.lit("#engineering"))
  .join(
    chat_msgs.filter(F.col('channel') == F.lit("#data-team")),
    on='sender_id',
    how="inner"
  )
  .select(F.col('sender_id'))
  .distinct()
)
