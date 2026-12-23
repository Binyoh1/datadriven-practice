import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_job_rank = Window.orderBy(F.desc('total_rows'))

result = (
  batch_jobs
  .groupBy('job_name')
  .agg(F.sum('rows_done').alias('total_rows'))
  .withColumn(
    'rnk',
    F.dense_rank().over(ws_job_rank)
  )
  .filter(F.col('rnk') <= 5)
  .select(
    F.col('job_name'),
    F.col('rnk')
  )
)
