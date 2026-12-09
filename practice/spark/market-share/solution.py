import pyspark.sql.functions as F
result = (
  products
  .join(
    transactions,
    on='product_id',
    how="inner"
  )
  .groupBy('category')
  .agg(
    F.round(
      F.sum(F.col('in_stock') * F.col('total_amount')) * 100
      / F.sum('total_amount')
    ).cast('int').alias('in_stock_revenue_pct')
  )
  .orderBy(
    F.desc('in_stock_revenue_pct'),
    F.asc('category')
  )
)
