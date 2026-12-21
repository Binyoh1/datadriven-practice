import pyspark.sql.functions as F

valid_users = (
  products
  .filter(F.col('category') == F.lit("Electronics"))
  .join(
    transactions,
    on='product_id',
    how="inner"
  )
  .select(F.col('user_id'))
  .distinct()
)

result = (
  valid_users
  .join(
    page_views,
    on='user_id',
    how="inner"
  )
  .agg(
    (F.count('view_id') / F.count_distinct('user_id')).alias('avg_page_views')
  )
)
