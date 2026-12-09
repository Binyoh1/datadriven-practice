WITH combined_costs AS (
  SELECT 
    region,
    svc_name,
    amount
  FROM cloud_costs
  UNION ALL
  SELECT
    region,
    svc_name,
    amount
  FROM cost_allocs
),
region_agg AS (
  SELECT
    region,
    svc_name,
    ROW_NUMBER() OVER (PARTITION BY region ORDER BY amount DESC) AS max_rank,
    ROW_NUMBER() OVER (PARTITION BY region ORDER BY amount) AS min_rank
  FROM combined_costs
),
region_max AS (
  SELECT 
    region,
    svc_name
  FROM region_agg
  WHERE max_rank = 1
),
region_min AS (
  SELECT
    region,
    svc_name
  FROM region_agg
  WHERE min_rank = 1
)
SELECT
  rm1.region,
  rm1.svc_name AS most_expensive,
  rm2.svc_name AS cheapest
FROM region_max rm1
JOIN region_min rm2 ON rm1.region = rm2.region
