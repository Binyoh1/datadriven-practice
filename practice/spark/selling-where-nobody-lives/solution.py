import pyspark.sql.functions as F

result = (
  orders
  .filter(
    (F.col('region').isNotNull())
    & (F.col('status').isin("Shipped", "Completed"))
    & (F.col('profit') > 1200)
  )
  .select('region')
  .distinct()
)
