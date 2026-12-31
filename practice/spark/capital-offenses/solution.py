import pyspark.sql.functions as F

result = (
  infra_nodes
  .groupBy(
    F.col('region'),
    F.lower(F.split_part(F.col('hostname'), F.lit("-"), F.lit(1))).alias('role')
  )
  .agg(
    F.count_distinct('hostname').alias('hostname_count'),
    F.count_distinct(F.split_part(F.col('hostname'), F.lit("-"), F.lit(1)))
      .alias('spelling_count')
  )
  .filter(F.col('spelling_count') > 1)
  .select(
    F.col('region'),
    F.col('role'),
    F.col('hostname_count')
  )
)
