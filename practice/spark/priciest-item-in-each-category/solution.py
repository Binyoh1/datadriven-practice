import pyspark.sql.functions as F

cat_max = (
  products
  .groupBy('category')
  .agg(F.max('price').alias('max_price'))
)

result = (
  products.alias('p')
  .join(
    cat_max.alias('cm'),
    on=(
      (F.col('p.category') == F.col('cm.category')) 
      & (F.col('p.price') == F.col('cm.max_price'))
    ),
    how="inner"
  )
  .select(
    F.col('cm.category'),
    F.col('p.product_name'),
    F.col('p.price')
  )
  .orderBy(
    F.asc('cm.category'),
    F.asc('p.product_name')
  )
)
