WITH team_aggs AS (
  SELECT
    LOWER(team_name) AS team_name,
    SUM(amount) AS total_spend,
    SUM(amount) * 1.0 / COUNT(DISTINCT svc_name) AS avg_svc_spend
  FROM cost_allocs
  GROUP BY LOWER(team_name)
),
team_summary AS (
  SELECT 
    team_name,
    total_spend,
    avg_svc_spend,
    2 * AVG(total_spend) OVER () AS team_avg_2x
  FROM team_aggs
)
SELECT 
  team_name,
  total_spend,
  avg_svc_spend
FROM team_summary
WHERE total_spend < team_avg_2x
