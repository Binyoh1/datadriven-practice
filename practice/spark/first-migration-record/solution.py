import pyspark.sql.functions as F

first_migrations = (
  migrations
  .groupBy('db_name')
  .agg(F.min('migr_id').alias('migr_id'))
)

result = (
  migrations
  .join(
    first_migrations,
    on='migr_id',
    how="inner"
  )
)
