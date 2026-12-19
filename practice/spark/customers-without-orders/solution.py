import pyspark.sql.functions as F

result = (
  users
  .join(
    transactions,
    on='user_id',
    how="left_anti"
  )
  .agg(F.count('*').alias('no_order_count'))
)
