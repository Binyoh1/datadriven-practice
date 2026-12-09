WITH mdl_frameworks AS (
  SELECT 
    mdl_name,
    framework,
    COUNT(DISTINCT version) AS version_count,
    AVG(accuracy) AS avg_accuracy,
    RANK() OVER (
      PARTITION BY mdl_name
      ORDER BY COUNT(DISTINCT version) DESC, AVG(accuracy) DESC
    ) AS mdl_version_rank
  FROM ml_models
  GROUP BY 
    mdl_name,
    framework
)
SELECT
  mdl_name,
  framework,
  avg_accuracy
FROM mdl_frameworks
WHERE mdl_version_rank = 1
QUALIFY DENSE_RANK() OVER (ORDER BY avg_accuracy DESC) <= 3
ORDER BY avg_accuracy DESC
