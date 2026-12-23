import pyspark.sql.functions as F

max_accuracy = ml_models.select(F.max('accuracy')).first()[0]
result = (
  ml_models
  .filter(F.col('accuracy') == max_accuracy)
  .select(
    F.col('mdl_name'),
    F.col('accuracy')
  )
  .distinct()
  .sort(F.asc('mdl_name'))
)
