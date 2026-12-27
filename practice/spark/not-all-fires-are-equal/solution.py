import pyspark.sql.functions as F

result = (
  svc_health.select(F.col('svc_name')).distinct()
  .join(
    alert_events.filter(F.year('fired_at') == 2026),
    on='svc_name',
    how="inner"
  )
  .groupBy(F.lower('severity').alias('severity'))
  .agg(
    F.count('alert_id').alias('alert_count'),
    F.round(F.count('alert_id') / F.count_distinct('svc_name'), 1)
      .alias('avg_alert_count')
  )
  .filter(F.col('alert_count') > 1)
  .select(
    F.col('severity'),
    F.col('avg_alert_count')
  )
)
