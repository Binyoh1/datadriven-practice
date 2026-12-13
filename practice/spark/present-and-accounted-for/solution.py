import pyspark.sql.functions as F

result = (
  products.alias('p')
  .join(
    transactions.alias('t'),
    on='product_id',
    how="left"
  )
  .groupBy('product_name')
  .agg(
    F.coalesce(F.sum(
      F.when(F.col('category') == F.lit("Electronics"), F.col('total_amount'))), 0)
        .alias('electronics_total')
  )
  .orderBy(
    F.desc('electronics_total'),
    F.asc('product_name')
  )
)
