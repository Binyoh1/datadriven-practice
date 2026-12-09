import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_alert = Window.partitionBy('svc_name').orderBy(F.asc('fired_at'))

oldest_unresolved_alerts = (
  alert_events
  .filter(F.col('resolved').isNull())
  .groupBy(F.col('svc_name').alias('svc_name_2'))
  .agg(F.min('fired_at').alias('earliest_at'))
)

result = (
  alert_events
  .join(
    oldest_unresolved_alerts,
    on=(
      (F.col('svc_name') == F.col('svc_name_2')) 
      & (F.col('fired_at') == F.col('earliest_at'))
      ),
    how="inner"
  )
  .select(
    F.col('svc_name'),
    F.col('alert_id'),
    F.col('severity'),
    F.col('status'),
    F.col('fired_at')
  )
  .orderBy(F.asc('svc_name'))
)
