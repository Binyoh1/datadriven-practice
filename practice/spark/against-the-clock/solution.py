import pyspark.sql.functions as F

result = (
  batch_jobs
  .filter(
    (F.col('ended').isNull())
    | (F.col('ended') < F.col('started'))
  )
  .select(
    F.col('job_id'),
    F.col('job_name'),
    ((F.unix_timestamp('ended') - F.unix_timestamp('started')) / 60)
      .cast("int").alias('runtime_minutes')
  )
)
