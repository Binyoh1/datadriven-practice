import pyspark.sql.functions as F

result = (
  cost_allocs
  .groupBy(F.lower('team_name').alias('team_name'))
  .agg(
    F.min('amount').alias('min_amount'),
    F.coalesce(F.sum(F.when(F.col('category') == F.lit("network"), F.col('amount'))), 0)
      .alias('network_amount'),
    F.coalesce(F.sum(F.when(F.col('category') == F.lit("ml"), F.col('amount'))), 0)
      .alias('ml_amount')
  )
  .filter(F.col('network_amount') > F.col('ml_amount'))
  .select(
    F.col('team_name'),
    F.col('min_amount')
  )
  .orderBy(F.asc('min_amount'))
)
