import pyspark.sql.functions as F

result = (
  data_pipes
  .filter(F.col('dur_secs').isNotNull())
  .groupBy(F.date_format(F.col('start_at'), "MM").alias('month'))
  .agg(F.count('pipe_id').alias('pipeline_runs'))
  .orderBy(F.desc('pipeline_runs'))
  .limit(1)
)
