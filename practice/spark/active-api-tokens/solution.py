import pyspark.sql.functions as F

result = (
  api_tokens
  .filter(F.col('last_used').isNotNull())
)
