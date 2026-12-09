import pyspark.sql.functions as F

result = (
  products
  .select(F.col('category'))
  .distinct()
)
