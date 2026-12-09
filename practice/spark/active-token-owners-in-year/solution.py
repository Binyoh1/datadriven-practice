import pyspark.sql.functions as F

result = (
  api_tokens
  .filter(F.year(F.col('issued').cast('date')) == 2026)
  .select(F.count_distinct('owner_id').alias('distinct_owners'))
)
