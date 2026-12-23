import pyspark.sql.functions as F

result = (
  migrations
  .filter(
    F.col('version') == (
      migrations
      .filter(
        F.col('migr_id') == (
          migrations.agg(F.max('migr_id'))
        )
      )
      .select(F.col('version'))
    )
  )
)
