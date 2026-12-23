import pyspark.sql.functions as F

result = (
  transactions
  .agg(
    F.sum('total_amount').alias('total_revenue'),
    F.count_distinct('user_id').alias('unique_customers')
  )
)
