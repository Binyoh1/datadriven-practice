import pyspark.sql.functions as F

result = (
  stream_msgs
  .groupBy('topic')
  .agg(F.count('msg_id').alias('msg_count'))
  .filter(F.col('msg_count') < 6)
)
