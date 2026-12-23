import pyspark.sql.functions as F

result = (
  api_calls
  .groupBy('endpoint')
  .agg(F.count_distinct('user_id').alias('user_count'))
  .filter(F.col('user_count') > 60)
)
