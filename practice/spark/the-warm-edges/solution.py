import pyspark.sql.functions as F

valid_edge_locs = (
  cdn_logs
  .filter(
    (F.col('cache_hit') == 1) 
    &  (F.col('req_path').contains("api"))
  )
  .select('edge_loc')
  .distinct()
)

result = (
  cdn_logs
  .filter(
    F.col('req_path').contains("api")
    & (F.col('edge_loc').isin(valid_edge_locs.select('edge_loc')))
  )
  .groupBy('edge_loc', 'req_path')
  .agg(F.sum('bytes').alias('total_bytes'))
  .sort(F.asc('total_bytes'))
)
