import pyspark.sql.functions as F
from pyspark.sql.window import Window

ws_job_first = Window.partitionBy('job_name')

result = (
  batch_jobs
  .withColumn(
    'first_run',
    F.min('started').over(ws_job_first)
  )
  .filter(F.col('started') == F.col('first_run'))
  .select(
    F.col('job_name'),
    F.col('rows_done')
  )
  .orderBy(F.asc('job_name'))
)
