WITH quarterly AS (
  SELECT
    YEAR(deploy_at) AS year,
    EXTRACT(QUARTER FROM deploy_at) AS quarter,
    COUNT(log_id) AS deploys
  FROM deploy_logs
  GROUP BY 
    quarter,
    year
)
SELECT
  CONCAT(year::VARCHAR, '-Q', quarter) AS quarter,
  SUM(deploys) / 13.0 AS deploys_per_week
FROM quarterly
GROUP BY CONCAT(year::VARCHAR, '-', quarter)
ORDER BY 
  deploys_per_week DESC,
  quarter
