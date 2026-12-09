import pyspark.sql.functions as F

transaction_features = (
  ml_features
  .filter(F.col('source') == F.lit("transactions"))
  .groupBy(
    F.col('feat_name'),
    F.lower('dtype').alias('dtype')
  )
  .agg(
    F.avg('avg_val').alias('avg_val'),
    F.avg('null_pct').alias('avg_null_pct')
  )
)

excluded_features = (
  ml_features
  .filter(F.col('source').isin("page_views", "ad_impressions"))
  .select(
    F.col('feat_name'),
    F.lower('dtype').alias('dtype')
  )
  .distinct()
)

result = (
  transaction_features
  .join(
    excluded_features,
    on=['feat_name', 'dtype'],
    how="left_anti"
  )
)
