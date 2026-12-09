import pyspark.sql.functions as F

result = (
  push_notifs_2fa
  .filter(F.col('status') == F.lit("delivered"))
  .groupBy('platform')
  .agg(
    F.round(F.sum(F.when(F.col('opened'), 1)) / F.count('notif_id'), 2)
      .alias('confirmation_rate'),
    F.round(F.sum(F.when(~F.col('opened'), 1)) / F.count('notif_id'), 2)
      .alias('ignored_rate')
  )
  .orderBy(F.desc('confirmation_rate'))
)
