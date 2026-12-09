WITH region_summary AS (
  SELECT 
    region,
    LOWER(provider) AS provider,
    ROUND(SUM(amount) * 1.0 / COUNT(DISTINCT svc_name)) AS cost_density
  FROM cloud_costs
  WHERE TO_CHAR(bill_date, 'yyyy-MM') < (
    SELECT MAX(TO_CHAR(bill_date, 'yyyy-MM'))
    FROM cloud_costs
  )
  GROUP BY
    region,
    LOWER(provider)
),
region_ranking AS (
  SELECT 
    region,
    provider,
    cost_density,
    RANK() OVER (PARTITION BY region ORDER BY cost_density DESC) AS rank_high,
    RANK() OVER (PARTITION BY region ORDER BY cost_density ASC) AS rank_low
  FROM region_summary
)
SELECT 
  region,
  provider,
  cost_density
FROM region_ranking
WHERE rank_high = 1
  OR rank_low = 1
