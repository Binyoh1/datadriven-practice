import pyspark.sql.functions as F

result = (
  products
  .filter(F.col('price').between(90, 200))
  .select(F.col('category'))
  .distinct()
  .sort(F.asc('category'))
 )
