SELECT 
  LOWER(framework) AS framework,
  REPLACE(REPLACE(REPLACE(version, 'v', ''), '-beta', ''), '.0.0', '.0') AS version,
  ROUND(AVG(accuracy), 2) AS avg_accuracy
FROM ml_models
WHERE version NOT LIKE '3.%'
GROUP BY
  LOWER(framework),
  REPLACE(REPLACE(REPLACE(version, 'v', ''), '-beta', ''), '.0.0', '.0')
