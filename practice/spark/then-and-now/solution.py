import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_model = (
  Window.partitionBy('mdl_name')
  .orderBy(
    F.desc('train_at'),
    F.desc('model_id')
  )
)

valid_models = (
  ml_models
  .filter(
    (F.col('accuracy').isNotNull()) 
    & (F.col('train_at') != F.lit(""))
  )
  .select(
    F.col('mdl_name').alias('model_name'),
    F.col('accuracy'),
    F.rank().over(ws_model).alias('model_rank')
  )
)

result = (
  valid_models
  .groupBy('model_name')
  .agg(
    F.avg('accuracy').alias('avg_lifetime_accuracy'),
    F.avg(F.when(F.col('model_rank') != 1, F.col('accuracy')))
      .alias('avg_earlier_versions'),
    F.min(F.when(F.col('model_rank') == 1, F.col('accuracy')))
      .alias('latest_accuracy')
  )
  .select(
    F.col('model_name'),
    F.round(F.col('avg_lifetime_accuracy'), 2).alias('avg_lifetime_accuracy'),
    F.col('latest_accuracy'),
    F.round(F.col('latest_accuracy') - F.col('avg_earlier_versions'), 2)
      .alias('difference')
  )
)
