import pyspark.sql.functions as F

result = (
  products
  .filter(F.col('in_stock'))
  .agg(F.count('product_id').alias('in_stock_count'))
)
