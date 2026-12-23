import pyspark.sql.functions as F

result = (
  api_tokens
  .filter(F.year('issued') == 2026)
  .agg(F.count_distinct('owner_id').alias('distinct_owners'))
)
