import pyspark.sql.functions as F

result = (
  feat_flags
  .filter(F.col('created') < F.date_add(F.lit("2026-05-01"), -730))
  .select(
    F.col('flag_name'),
    F.col('owner'),
    F.when(F.col('enabled'), F.lit("Yes")).otherwise(F.lit("No"))
      .alias('still_enabled'),
    F.floor(F.datediff(F.lit("2026-05-01"), F.col('created')) / 365)
      .alias('years_since_creation')
  )
  .orderBy(
    F.asc('flag_name'),
    F.asc('owner'),
    F.asc('years_since_creation'),
    F.asc('still_enabled')
  )
)
