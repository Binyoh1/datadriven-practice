import pyspark.sql.functions as F

result = (
  batch_jobs
  .groupBy('job_name')
  .agg(F.min('started').alias('started'))
  .join(
    batch_jobs,
    on=['job_name', 'started'],
    how="inner"
  )
  .select(
    F.col('job_name'),
    F.col('rows_done')
  )
  .orderBy(F.asc('job_name'))
)
