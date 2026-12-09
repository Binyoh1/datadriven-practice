import pyspark.sql.functions as F

valid_users = (
  cost_allocs
  .select(F.left(F.col('period'), 4).alias('year'))
  .distinct()
  .orderBy(F.desc('year'))
  .limit(3)
  .offset(1)  
)

result = (
  cost_allocs
  .withColumn(
    'year',
    F.left(F.col('period'), 4)
  )
  .join(
    valid_users,
    on='year',
    how="inner"
  )
  .groupBy(
    F.col('category'),
    F.col('year')
  )
  .agg(
    F.sum('amount').alias('total_spend'),
    F.sum(
      F.when(F.col('region') == F.lit("us-east-1"), F.col('amount')).otherwise(0)
    ).alias('us_east_spend'),
    F.count('alloc_id').alias('entry_count')
  )
  .orderBy(F.desc('entry_count'))
)
