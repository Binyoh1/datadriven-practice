import pyspark.sql.functions as F

result = (
  users.filter(F.col('age_bucket').isNotNull())
  .join(
    search_queries,
    on='user_id',
    how="inner"
  )
  .groupBy('age_bucket')
  .agg(
    F.count('query_id').alias('total_searches'),
    F.sum(F.when(F.col('clicked_result').isNotNull(), 1)).alias('successful_searches')
  )
  .withColumn(
    'success_rate',
    F.col('successful_searches') / F.col('total_searches')
  )
  .orderBy(F.asc('age_bucket'))
)
