import pyspark.sql.functions as F

result = (
  orders
  .filter(F.col('status') != F.lit("Cancelled"))
  .groupBy('region')
  .agg(F.sum('profit').alias('total_profit'))
  .orderBy(F.desc('total_profit'))
)
