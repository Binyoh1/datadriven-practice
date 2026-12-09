WITH valid_models AS (
  SELECT
    mdl_name AS model_name,
    accuracy,
    RANK() OVER (
      PARTITION BY mdl_name
      ORDER BY train_at DESC, model_id DESC
    ) AS model_rank
  FROM ml_models
  WHERE train_at IS NOT NULL
    AND accuracy IS NOT NULL
),
model_summary AS (
  SELECT 
    model_name,
    AVG(accuracy) AS avg_lifetime_accuracy,
    MAX(CASE WHEN model_rank = 1 THEN accuracy END) AS latest_accuracy,
    AVG(CASE WHEN model_rank <> 1 THEN accuracy END) AS avg_earlier_versions
  FROM valid_models
  GROUP BY model_name
)
SELECT
  model_name,
  ROUND(avg_lifetime_accuracy, 2) AS avg_lifetime_accuracy,
  latest_accuracy,
  ROUND(latest_accuracy - avg_earlier_versions, 2) AS difference
FROM model_summary
