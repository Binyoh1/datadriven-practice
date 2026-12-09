SELECT 
  cost_id,
  amount,
  svc_name,
  'Highest Cost' AS cost_type
FROM cloud_costs
WHERE amount = (
  SELECT MAX(amount)
  FROM cloud_costs
)
UNION ALL
SELECT 
  cost_id,
  amount,
  svc_name,
  'Lowest Cost' AS cost_type
FROM cloud_costs
WHERE amount = (
  SELECT MIN(amount)
  FROM cloud_costs
)
