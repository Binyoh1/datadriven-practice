import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_region_high = Window.partitionBy('region').orderBy(F.desc('cost_density'))
ws_region_low = Window.partitionBy('region').orderBy(F.asc('cost_density'))

latest_month = (
  cloud_costs
  .agg(
    F.max(F.date_format(F.col('bill_date'), F.lit("yyyy-MM"))).alias('latest_month')
  )
)

result = (
  cloud_costs
  .crossJoin(latest_month)
  .filter(F.col('bill_date') < F.col('latest_month'))
  .groupBy(
    F.col('region'),
    F.lower('provider').alias('provider')
  )
  .agg(
    F.round(F.sum('amount') / F.count_distinct('svc_name')).alias('cost_density')
  )
  .withColumns({
    'rank_low': F.rank().over(ws_region_low),
    'rank_high': F.rank().over(ws_region_high),
  })
  .filter(
    (F.col('rank_high') == F.lit(1))
    | (F.col('rank_low') == F.lit(1))
  )
  .select(
    F.col('region'),
    F.col('provider'),
    F.col('cost_density')
  )
)
