import pyspark.sql.functions as F

healthy_checks = (
  svc_health.
  filter(
    (F.col('status') == F.lit("healthy"))
    & (F.col('latency').isNotNull())
    )
)

result = (
  healthy_checks.alias('c1')
  .join(
    healthy_checks.alias('c2'),
    on=(
      (F.col('c1.region') == F.col('c2.region'))
      & (F.col('c1.check_id') != F.col('c2.check_id'))
    ),
    how="inner"
  )
  .filter(F.abs(F.col('c1.uptime') - F.col('c2.uptime')) <= 5.0)
  .groupBy('c1.svc_name')
  .agg(
    F.avg(F.abs(F.col('c1.latency') - F.col('c2.latency')))
      .alias('avg_latency_diff')
  )
)
