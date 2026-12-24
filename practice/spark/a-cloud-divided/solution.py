import pyspark.sql.functions as F

result = (
  cost_allocs.alias('ca')
  .join(
    cloud_costs.alias('cc'),
    on=['svc_name', 'region'],
    how="inner"
  )
  .select(
    F.col('ca.svc_name'),
    F.col('ca.region'),
    F.col('cc.amount').alias('actual_cost'),
    F.col('ca.amount').alias('budget'),
    F.when(F.col('ca.amount') < F.col('cc.amount'), F.lit("over"))
      .when(F.col('ca.amount') > F.col('cc.amount'), F.lit("under"))
      .otherwise(F.lit("on_target"))
      .alias('budget_flag')
  )
)
