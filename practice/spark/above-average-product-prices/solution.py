import pyspark.sql.functions as F

base_prices = (
  transactions
  .groupBy('product_id')
  .agg(F.min('total_amount').alias('base_price'))
)
avg_base_price = base_prices.agg(F.avg('base_price')).first()[0]
result = (
  base_prices
  .filter(F.col('base_price') > avg_base_price)
)
