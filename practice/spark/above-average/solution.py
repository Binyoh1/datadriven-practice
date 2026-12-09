import pyspark.sql.functions as F

catalog_avg = products.agg(F.avg('price').alias('catalog_avg'))

result = (
  products
  .crossJoin(catalog_avg)
  .filter(F.col('price') > F.col('catalog_avg'))
  .select(
    F.col('product_name'),
    F.col('category'),
    F.col('price'),
    F.col('catalog_avg')
  )
  .orderBy(F.desc('price'))
)
