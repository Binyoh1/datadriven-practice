import pyspark.sql.functions as F

result = (
  alert_events
  .withColumn(
    'severity',
    F.lower('severity')
  )
  .groupBy('svc_name')
  .agg(
    F.count('alert_id').alias('total_alerts'),
    F.sum(F.when(F.col('severity') == F.lit("critical"), 1).otherwise(0))
      .alias('critical_count'),
    F.sum(F.when(F.col('severity') == F.lit("high"), 1).otherwise(0))
      .alias('high_count'),
    F.sum(F.when(F.col('ack_by').isNull(), 1).otherwise(0))
      .alias('unacked_acount'),
    (F.count('alert_id') / F.count_distinct('status')).cast("int")
      .alias('avg_per_status')
  )
  .orderBy(F.desc('total_alerts'))
)
