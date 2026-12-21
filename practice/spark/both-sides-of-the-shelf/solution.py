import pyspark.sql.functions as F

result = (
  users
  .join(
    api_tokens,
    on=(F.col('user_id') == F.col('owner_id')),
    how="inner"
  )
  .filter(F.col('scope').isin("read", "write"))
  .groupBy(
    F.col('owner_id'),
    F.col('username')
  )
  .agg(F.count_distinct('scope').alias('scope_count'))
  .filter(F.col('scope_count') == 2)
  .select(
    F.col('owner_id'),
    F.col('username')
  )
)
