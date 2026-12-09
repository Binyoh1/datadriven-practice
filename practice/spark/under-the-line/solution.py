import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_team_avg = Window.rowsBetween(Window.unboundedPreceding)

team_summary = (
  cost_allocs
  .groupBy(F.lower('team_name').alias('team_name'))
  .agg(
    F.sum('amount').alias('total_spend'),
    (F.sum('amount') / F.count_distinct('svc_name')).alias('avg_svc_spend')
  )
  .withColumn(
    'team_avg_2x',
    2 * F.avg('total_spend').over(ws_team_avg)
  )
  .filter(
    F.col('total_spend') < F.col('team_avg_2x')
  )
  .select(
    F.col('team_name'),
    F.col('total_spend'),
    F.col('avg_svc_spend')
  )
)
