import pyspark.sql.functions as F

first_sales = (
  products
  .join(
    transactions,
    on='product_id',
    how="inner"
  )
  .groupBy(
    F.col('product_name'),
    F.col('category')
  )
  .agg(F.min('transaction_date').alias('first_sale'))
  .crossJoin(
    transactions
    .agg(F.add_months(F.max('transaction_date'), -9).alias('cutoff_date'))
  )
  .filter(F.col('first_sale') >= F.col('cutoff_date'))
)

product_summary = (
  first_sales.alias('fs')
  .join(
    products.alias('p'),
    on='category',
    how="inner"
  )
  .join(
    transactions.alias('t'),
    on='product_id',
    how="right"
  )
  .groupBy(
    F.col('fs.product_name'),
    F.col('fs.category'),
    F.col('fs.first_sale')
  )
  .agg(
    F.sum(
      F.when(
        (F.col('t.transaction_date') 
          >= F.date_add(F.col('fs.first_sale'), -30)) 
        & (F.col('t.transaction_date') 
          < F.col('fs.first_sale')),
        F.col('t.total_amount')
      ).otherwise(0)
    ).alias('pre_entry_sales'),
    F.sum(
      F.when(
        (F.col('t.transaction_date') 
          >= F.col('fs.first_sale')) 
        & (F.col('t.transaction_date') 
          < F.date_add(F.col('fs.first_sale'), 30)),
        F.col('t.total_amount')
      ).otherwise(0)
  ).alias('post_entry_sales')
  )
  .filter(F.col('product_name').isNotNull())
)

result = (
  product_summary
  .select(
    F.col('product_name'),
    F.col('category'),
    F.col('pre_entry_sales'),
    F.col('post_entry_sales'),
    F.round(
      (F.col('post_entry_sales') - F.col('pre_entry_sales')) * 100
      / F.coalesce(F.nullif(F.col('pre_entry_sales'), 0), F.col('post_entry_sales')),
      2
    ).alias('pct_change')
  )
)
