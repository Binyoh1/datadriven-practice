import pyspark.sql.functions as F

critical_counts = (
  alert_events
  .filter(F.lower('severity') == F.lit("critical"))
  .groupBy('svc_name')
  .agg(F.count('alert_id').alias('critical_alerts'))
)

result = (
  alert_events
  .join(
    critical_counts,
    on='svc_name',
    how="inner"
  )
  .filter(
    F.col('critical_alerts') == (
      critical_counts.agg(F.max('critical_alerts'))
    )
  )
)
