import pyspark.sql.functions as F

result = (
  cost_allocs.alias('ca')
  .join(
    cloud_costs.alias('cc').select(F.col('svc_name')).distinct(),
    on='svc_name',
    how="inner"
  )
  .groupBy('svc_name')
  .agg(
    F.round(F.sum('ca.amount') / F.count_distinct(F.lower('ca.team_name')))
      .alias('budget_per_head')
  )
)
