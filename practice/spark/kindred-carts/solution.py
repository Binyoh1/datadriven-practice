import pyspark.sql.functions as F
 
cat_users1 = (
  products
  .join(
    transactions,
    on='product_id',
    how="inner"
  )
  .select(
    F.col('category'), 
    F.col('user_id').alias('user1')
  )
)
 
cat_users2 = (
  products
  .join(
    transactions,
    on='product_id',
    how="inner"
  )
  .select(
    F.col('category'), 
    F.col('user_id').alias('user2')
  )
)
 
result = (
  cat_users1
  .join(
    cat_users2,
    on='category',
    how="inner"
  )
  .filter(F.col('user1') < F.col('user2'))
  .groupBy(
    F.col('category'),
    F.col('user1'),
    F.col('user2'),
  )
  .agg(F.count('*').alias('shared_categories'))
)
