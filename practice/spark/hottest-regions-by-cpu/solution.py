import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_region_rank = Window.orderBy(F.desc('avg_cpu'))

result = (
  infra_nodes
  .groupBy('region')
  .agg(F.round(F.avg('cpu_pct'), 2).alias('avg_cpu'))
  .withColumn(
    'region_rank',
    F.dense_rank().over(ws_region_rank)
  )
  .filter(F.col('region_rank') <= 3)
  .select(
    F.col('region'),
    F.col('avg_cpu')
  )
)
