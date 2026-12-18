import pyspark.sql.functions as F

user_avgs = (
  transactions
  .groupBy('user_id')
  .agg(F.avg('total_amount').alias('avg_amount'))
)

ovr_avg = transactions.agg(F.avg('total_amount').alias('ovr_avg'))

result = (
  user_avgs
  .crossJoin(ovr_avg)
  .select(
    F.col('user_id'),
    F.when((F.col('avg_amount') - F.col('ovr_avg')) / F.col('ovr_avg') > 0.05, F.lit("high"))
      .when((F.col('avg_amount') - F.col('ovr_avg')) / F.col('ovr_avg') < -0.05, F.lit("low"))
      .otherwise(F.lit("medium"))
      .alias('tier')
  )
)
