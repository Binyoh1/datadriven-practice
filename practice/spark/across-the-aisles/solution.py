import pyspark.sql.functions as F

result = (
  users
  .join(
    transactions.filter(F.col('total_amount') < 500),
    on='user_id',
    how="inner"
  )
  .join(
    products,
    on='product_id',
    how="inner"
  )
  .groupBy('user_id')
  .agg(F.count_distinct('category').alias('category_count'))
  .filter(F.col('category_count') > 1)
  .orderBy(
    F.desc('category_count'),
    F.asc('user_id')
  )
)
