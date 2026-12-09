import pyspark.sql.functions as F

result = (
  products
  .join(
    transactions,
    on='product_id',
    how="inner"
  )
  .groupBy(
    F.col('category'),
    F.col('user_id')
  )
  .agg(
    F.count('transaction_id').alias('num_transactions'),
    F.sum('total_amount').alias('total_sales'),
    F.avg('total_amount').alias('avg_basket_size')
  )
  .withColumn(
    'segment',
    F.when(F.col('avg_basket_size') > 500, F.lit("High"))
      .when(F.col('avg_basket_size') >= 200, F.lit("Medium"))
      .otherwise(F.lit("Low"))
  )
  .groupBy(
    F.col('category'),
    F.col('segment'),
  )
  .agg(
    F.count('user_id').alias('unique_users'),
    F.sum('num_transactions').alias('total_transctions'),
    F.sum('total_sales').alias('total_sales'),
    F.avg('avg_basket_size').alias('avg_basket_size')
  )
)
