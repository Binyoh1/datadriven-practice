import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_mdl_version = (
  Window.partitionBy('mdl_name')
  .orderBy(F.desc('version_count'), F.desc('avg_accuracy'))
)
ws_mdl_accuracy = Window.orderBy(F.desc('avg_accuracy'))

result = (
  ml_models
  .groupBy(
    F.col('mdl_name'),
    F.col('framework')
  )
  .agg(
    F.count_distinct('version').alias('version_count'),
    F.avg('accuracy').alias('avg_accuracy')
  )
  .withColumn(
    'mdl_version_rank',
    F.rank().over(ws_mdl_version)
  )
  .filter(F.col('mdl_version_rank') == 1)
  .withColumn(
    'mdl_accuracy_rank',
    F.dense_rank().over(ws_mdl_accuracy)
  )
  .filter(F.col('mdl_accuracy_rank') <= 3)
  .select(
    F.col('mdl_name'),
    F.col('framework'),
    F.col('avg_accuracy')
  )
  .orderBy(F.desc('avg_accuracy'))
)
