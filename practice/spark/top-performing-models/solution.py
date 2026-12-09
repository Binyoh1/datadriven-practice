import pyspark.sql.functions as F

result = (
  ml_models
  .filter(F.col('accuracy') >= 0.9)
  .orderBy(F.desc('accuracy'))
)
