import pyspark.sql.functions as F

quarterly = (
  deploy_logs
    .groupBy(
      F.date_format(F.col('deploy_at'), "yyyy-").alias('year'),
      F.quarter('deploy_at').cast('string').alias('quarter_num')
    )
  .agg(F.count('log_id').alias('deploys'))
  .withColumn(
    'quarter',
    F.concat(F.col('year'), F.lit("Q"), F.col('quarter_num'))
  )
)

result = (
  quarterly
  .groupBy('quarter')
  .agg((F.sum('deploys') / 13).alias('deploys_per_week'))
  .orderBy(
    F.desc('deploys_per_week'),
    F.asc('quarter')
  )
)
