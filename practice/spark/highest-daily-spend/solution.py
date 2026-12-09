import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_daily_spend = (
  Window.partitionBy('transaction_date')
  .orderBy(F.desc('total_daily_spend'))
)

result = (
  users
  .join(
    transactions
    .filter(
      F.col('transaction_date')
        .between(F.lit("2026-03-01"), F.lit("2026-05-31"))
    ),
    on='user_id',
    how="inner"
  )
  .groupBy(
    F.col('username'),
    F.col('transaction_date')
  )
  .agg(F.sum('total_amount').alias('total_daily_spend'))
  .withColumn(
    'spend_rank',
    F.rank().over(ws_daily_spend)
  )
  .filter(F.col('spend_rank') == 1)
  .select(
    F.col('username'),
    F.col('total_daily_spend'),
    F.col('transaction_date')
  )
  .orderBy(
    F.asc('transaction_date'),
    F.asc('username')
  )
)
