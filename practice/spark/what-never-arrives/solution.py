import pyspark.sql.functions as F

result = (
  data_pipes
  .filter(F.lower('status') == F.lit("success"))
  .groupBy('pipe_name')
  .agg(F.sum(F.col('rows_in') - F.col('rows_out')).alias('records_dropped'))
  .orderBy(F.desc('records_dropped'))
)
