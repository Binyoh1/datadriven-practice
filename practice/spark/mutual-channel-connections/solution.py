import pyspark.sql.functions as F

engineering = (
  chat_msgs
  .filter(F.col('channel') == F.lit("#engineering"))
)

data_team = (
  chat_msgs
  .filter(F.col('channel') == F.lit("#data-team"))
)

result = (
  engineering
  .join(
    data_team,
    on='sender_id',
    how="inner"
  )
  .select(F.col('sender_id'))
  .distinct()
)
