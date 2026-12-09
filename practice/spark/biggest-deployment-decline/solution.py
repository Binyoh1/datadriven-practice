import pyspark.sql.functions as F

result = (
  deploy_logs.filter(F.year('deploy_at').between(2025, 2026))
  .join(
    svc_health.select(F.col('svc_name')).distinct(),
    on='svc_name',
    how="inner"
  )
  .groupBy('svc_name')
  .agg(
    F.count(F.when(F.year('deploy_at') == 2025, F.col('log_id')))
      .alias('deploys_2025'),
    F.count(F.when(F.year('deploy_at') == 2026, F.col('log_id')))
      .alias('deploys_2026')
  )
  .select(
    F.col('svc_name'),
    (F.col('deploys_2026') - F.col('deploys_2025')).alias('deploy_growth')
  )
  .orderBy(F.desc('deploy_growth'))
  .limit(1)
)
