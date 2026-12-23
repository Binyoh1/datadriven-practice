import pyspark.sql.functions as F

result = (
  alert_events
  .select(
    F.col('alert_id'),
    F.coalesce('ack_by', F.lit("unassigned")).alias('responder')
  )
  .groupBy('responder')
  .agg(F.count('alert_id').alias('responder_count'))
)
