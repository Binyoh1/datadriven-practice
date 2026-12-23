import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_prev_revenue = (
  Window.partitionBy('user_id')
  .orderBy(
    F.asc('revenue_year'),
    F.asc('revenue_month')
  )
)

revenue_months = (
  transactions
  .select(
    F.date_format(F.col('transaction_date'), F.lit("yyyy-MM")).alias('calendar_month'),
    F.year('transaction_date').alias('revenue_year'),
    F.month('transaction_date').alias('revenue_month')
  )
  .distinct()
)

user_months = (
  transactions
  .groupBy('user_id')
  .agg(
    F.date_format(F.min('transaction_date'), F.lit("yyyy-MM")).alias('first_month'),
    F.date_format(F.max('transaction_date'), F.lit("yyyy-MM")).alias('last_month')
  )
  .crossJoin(revenue_months)
  .filter(F.col('calendar_month').between(F.col('first_month'), F.col('last_month')))
)

result = (
  user_months.alias('u')
  .join(
    transactions.alias('t'),
    on=(
      (F.col('u.user_id') == F.col('t.user_id'))
      & (
        F.col('u.calendar_month') 
        == F.date_format(F.col('t.transaction_date'), F.lit("yyy-MM"))
      )
    ),
    how="left"
  )
  .groupBy(
    F.col('u.user_id'),
    F.col('u.revenue_year'),
    F.col('u.revenue_month')
  )
  .agg(F.sum('total_amount').alias('revenue'))
  .withColumn(
    'revenue_change',
    (
      F.col('revenue') 
      - F.coalesce(F.lag(F.col('revenue'), 1).over(ws_prev_revenue), 0)
    )
  )
  .filter(F.col('revenue') != 0)
)
