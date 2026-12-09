SELECT
  DISTINCT mdl_name,
  accuracy
FROM ml_models
WHERE accuracy = (
  SELECT MAX(accuracy)
  FROM ml_models
)
ORDER BY mdl_name;
