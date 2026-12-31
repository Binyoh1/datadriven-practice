import pyspark.sql.functions as F

result = (
  employees
  .filter(F.col('salary') > 100000)
  .select(
    F.col('employee_id'),
    F.col('emp_name'),
    F.col('department'),
    F.col('salary')
  )
)
