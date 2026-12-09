import pyspark.sql.functions as F

cm1 = (
  chat_msgs
  .select(
    F.col('sender_id').alias('user_id'),
    F.col('channel')
  )
)

cm2 = (
  chat_msgs.alias('cm1')
  .select(
    F.col('sender_id').alias('connected_id'),
    F.col('channel')
  )
)

connections = (
  cm1
  .join(
    cm2,
    on=((cm1.channel == cm2.channel) & (cm1.user_id != cm2.connected_id))
  )
  .select(
    F.col('user_id'),
    F.col('connected_id')
  )
  .distinct()
)

user_views = (
  page_views
  .select(
    F.col('user_id').alias('viewer_id'),
    F.col('page_url')
  )
  .distinct()
)

connection_views = (
  connections
  .join(
    user_views,
    on=connections.connected_id == user_views.viewer_id,
    how="inner"
  )
  .select(
    F.col('user_id'),
    F.col('connected_id'),
    F.col('page_url')
  )
)

result = (
  connection_views
  .join(
    user_views,
    on=(
      (connection_views.user_id == user_views.viewer_id) 
      & (connection_views.page_url == user_views.page_url)
    ),
    how="left_anti"
  )
  .groupBy(
    F.col('user_id'),
    F.col('page_url')
  )
  .agg(F.count_distinct('connected_id').alias('connected_count'))
  .filter(F.col('connected_count') >= 2)
  .select(
    F.col('user_id'),
    F.col('page_url')
  )
)
