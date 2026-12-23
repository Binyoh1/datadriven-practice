import pyspark.sql.functions as F

result = (
  cloud_costs
  .select(F.col('amount'))
  .distinct()
  .orderBy(F.desc('amount'))
  .limit(2)
  .offset(1)
)
