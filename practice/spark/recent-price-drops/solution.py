import pyspark.sql.functions as F

result = (
  products
  .join(
    transactions,
    on='product_id',
    how="left"
  )
  .groupBy(
    F.col('product_id'),
    F.col('product_name'),
    F.col('in_stock')
  )
  .agg(F.max('transaction_date').alias('max_date'))
  .filter(
    (F.col('in_stock'))
    | (F.col('max_date') >= F.date_add(F.current_date(), -7))
  )
  .select(
    F.col('product_id'),
    F.col('product_name')
  )
)
