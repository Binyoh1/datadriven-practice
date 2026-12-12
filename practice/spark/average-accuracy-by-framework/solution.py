import pyspark.sql.functions as F

result = (
  ml_models
  .groupBy(
    F.lower('framework').alias('framework'),
    F.replace(
      F.replace(
        F.replace(F.col('version'), F.lit("v"), F.lit("")),
        F.lit("-beta"),
        F.lit("")
      ),
      F.lit(".0.0"),
      F.lit(".0")
    ).alias('release_version')
  )
  .agg(F.round(F.avg('accuracy'), 2).alias('avg_accuracy'))
  .filter(F.col('release_version').cast("decimal").between(1.0, 2.1))
)
