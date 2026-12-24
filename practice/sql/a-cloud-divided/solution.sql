SELECT 
  a.svc_name,
  a.region,
  c.amount AS actual_cost,
  a.amount AS budget,
  CASE
    WHEN a.amount > c.amount THEN 'under'
    WHEN a.amount < c.amount THEN 'over'
    ELSE 'on_target'
  END AS budget_flag
FROM cost_allocs a
JOIN cloud_costs c ON a.svc_name = c.svc_name
  AND a.region = c.region
