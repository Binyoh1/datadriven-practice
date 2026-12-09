import pyspark.sql.functions as F

impression_summary = (
  ad_impressions
  .filter(F.col('user_id').isNotNull())
  .groupBy('ad_campaign')
  .agg(
    F.count('impression_id').alias('impressions'),
    F.sum('clicked').alias('clicks'),
    F.round(F.sum('clicked') * 100 / F.count('impression_id'), 2)
      .alias('ctr_pct'),
    F.count_distinct(F.when(F.col('clicked') == 1, F.col('user_id'))).alias('clickers')
  )
  .filter(F.col('clicks') >= 4)
)

conversion_summary = (
  ad_impressions
  .filter((F.col('clicked') == 1) & (F.col('user_id').isNotNull()))
  .join(
    transactions.filter(F.col('total_amount') > 0),
    on='user_id',
    how="inner"
  )
  .filter(
    F.col('transaction_date')
      .between(F.col('impression_time'), F.date_add(F.col('impression_time'), 7))
  )
  .groupBy('ad_campaign')
  .agg(F.count_distinct('user_id').alias('conversions'))
)

result = (
  impression_summary
  .join(
    conversion_summary,
    on='ad_campaign',
    how="left"
  )
  .select(
    F.col('ad_campaign'),
    F.col('impressions'),
    F.col('clicks'),
    F.col('ctr_pct'),
    F.coalesce(F.col('conversions'), 0).alias('conversions'),
    (F.col('conversions') * 100 / F.col('clickers')).alias('conversion_rate_pct')
  )
)
