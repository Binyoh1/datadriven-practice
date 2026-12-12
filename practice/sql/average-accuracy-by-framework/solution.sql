SELECT 
  LOWER(framework) AS framework,
  REPLACE(REPLACE(REPLACE(version, 'v', ''), '-beta', ''), '.0.0', '.0') AS release_version,
  ROUND(AVG(accuracy), 2) AS avg_accuracy
FROM ml_models
WHERE CAST(release_version AS DECIMAL) BETWEEN 1.0 AND 2.1
GROUP BY
  framework,
  release_version
