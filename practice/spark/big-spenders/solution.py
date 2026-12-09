import pyspark.sq.functions as F

result = (
  transactions
  .filter(F.col('total_amount') > 0)
  .groupBy('user_id')
  .agg(
    F.sum('total_amount').alias('lifetime_spend'),
    F.count(F.lit(1)).alias('tx_count')
  )
  .filter(F.col('tx_count') >= 13)
  .sort(F.desc('lifetime_spend'))
)
