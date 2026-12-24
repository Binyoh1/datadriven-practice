SELECT 
  ca.svc_name,
  ROUND(SUM(ca.amount) / COUNT(DISTINCT LOWER(ca.team_name))) AS budget_per_head
FROM cost_allocs ca
WHERE EXISTS (
  SELECT 1
  FROM cloud_costs cc
  WHERE ca.svc_name = cc.svc_name
)
GROUP BY ca.svc_name
