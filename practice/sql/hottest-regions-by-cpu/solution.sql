WITH region_ranking AS (
  SELECT 
    region,
    ROUND(AVG(cpu_pct), 2) AS avg_cpu,
    DENSE_RANK() OVER (ORDER BY AVG(cpu_pct) DESC) AS region_rank
  FROM infra_nodes
  GROUP BY region
)
SELECT 
  region,
  avg_cpu
FROM region_ranking
WHERE region_rank <= 3
