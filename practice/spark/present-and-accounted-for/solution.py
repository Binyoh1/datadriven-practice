import pyspark.sql.functions as F

result = (
  products.alias('p')
  .join(
    transactions.alias('t'),
    on=(
      (F.col('p.product_id') == F.col('t.product_id'))
      & (F.col('p.category') == F.lit("Electronics"))
    ),
    how="left"
  )
  .groupBy('product_name')
  .agg(F.coalesce(F.sum('total_amount'), 0).alias('electronics_total'))
  .orderBy(
    F.desc('electronics_total'),
    F.asc('product_name')
  )
)
