import pyspark.sql.functions as F

result = (
  products
  .agg(
    F.round(
      F.avg(F.when((F.col('in_stock')) & (F.col('rating') >= 4.0), 1).otherwise(0))
      * 100,
      2
    ).alias('avg_pct_in_stock_high_rated')
  )
)
