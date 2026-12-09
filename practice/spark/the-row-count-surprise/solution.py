import pyspark.sql.functions as F

inner_join = (
  users
  .join(
    ad_impressions,
    on='user_id',
    how="inner"
  )
  .agg(F.count('*').alias('row_count'))
  .select(
    F.lit("inner_join").alias('join_type'),
    F.col('row_count')
  )
)

left_join = (
  users
  .join(
    ad_impressions,
    on='user_id',
    how="left_outer"
  )
  .agg(F.count('*').alias('row_count'))
  .select(
    F.lit("left_join").alias('join_type'),
    F.col('row_count')
  )
)

full_outer_join = (
  users
  .join(
    ad_impressions,
    on='user_id',
    how="full_outer"
  )
  .agg(F.count('*').alias('row_count'))
  .select(
    F.lit("full_outer_join").alias('join_type'),
    F.col('row_count')
  )
)

result = (inner_join.union(left_join).union(full_outer_join))
