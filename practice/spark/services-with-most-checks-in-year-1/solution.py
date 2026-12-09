import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_svc = Window.partitionBy('svc_name').orderBy(F.desc('check_count'))

check_summary = (
  svc_health
  .filter(F.lower('status') != "healthy")
  .groupBy(
    F.col('svc_name'),
    F.year(F.to_date('checked')).alias('year')
  )
  .agg(
    F.count('check_id').alias('check_count'),
    F.max(F.date_format(F.to_date('checked'), "yyyy-MM")).alias('last_trouble_month')
  )
  .withColumn(
    'check_rank',
    F.rank().over(ws_svc)
  )
  .filter(F.col('check_rank') == 1)
  .select(
    F.col('svc_name'),
    F.col('year'),
    F.col('check_count'),
    F.col('last_trouble_month')
  )
)
