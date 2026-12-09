import pyspark.sql.functions as F

new_firsts = (
  page_views
  .filter(F.col('page_url') == F.lit("new_editor"))
  .groupBy('user_id')
  .agg(F.min('viewed_at').alias('first_new_view'))
)

classic_firsts = (
  page_views
  .filter(F.col('page_url') == F.lit("classic_editor"))
  .groupBy('user_id')
  .agg(F.min('viewed_at').alias('first_classic_view'))
)

result = (
  new_firsts.alias('nf')
  .join(
    classic_firsts.alias('cf'),
    on=(F.col('nf.user_id') == F.col('cf.user_id')),
    how="left"
  )
  .filter(
    (F.col('nf.first_new_view') < F.col('cf.first_classic_view'))
    | (F.col('cf.first_classic_view').isNull())
  )
  .select(F.col('nf.user_id'))
)
