import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_region_max = Window.partitionBy('region').orderBy(F.desc('amount'))
ws_region_min = Window.partitionBy('region').orderBy(F.asc('amount'))

combined_costs = (
  cloud_costs
  .select(
    F.col('region'),
    F.col('svc_name'),
    F.col('amount')
  )
  .union(
    cost_allocs
    .select(
      F.col('region'),
      F.col('svc_name'),
      F.col('amount')
    )
  )
)

region_agg = (
  combined_costs
  .select(
    F.col('region'),
    F.col('svc_name'),
    F.row_number().over(ws_region_max).alias('max_rank'),
    F.row_number().over(ws_region_min).alias('min_rank')
  )
)

result = (
  region_agg
  .filter(F.col('max_rank') == 1)
  .select(
    F.col('region'),
    F.col('svc_name').alias('most_expensive')
  )
  .join(
    region_agg
    .filter(F.col('min_rank') == 1)
    .select(
      F.col('region'),
      F.col('svc_name').alias('cheapest')
    ),
    on='region',
    how="inner"
  )
)
