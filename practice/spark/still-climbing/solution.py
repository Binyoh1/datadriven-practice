import pyspark.sql.functions as F

result = (
  svc_health
  .filter(
    (F.col('checked') >= F.lit("2026-02-01"))
    & (F.col('checked') < F.lit("2026-04-01"))
  )
  .groupBy('svc_name')
  .agg(
    F.floor((100 * F.sum(F.when(F.month('checked') == 3, 1).otherwise(0))) 
    / (
      F.sum(F.when(F.month('checked') == 3, 1).otherwise(0))
      + F.sum(F.when(F.month('checked') == 2, 1))
    )).alias('march_share_pct')
  )
)
