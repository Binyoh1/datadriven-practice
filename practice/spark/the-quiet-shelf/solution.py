import pyspark.sql.functions as F

result = (
  products
  .join(
    transactions,
    on='product_id',
    how="left_anti"
  )
  .select(
    F.col('product_id'),
    F.col('product_name'),
    F.col('category')
  )
)
