SELECT 
  LOWER(team_name) AS team_name,
  MIN(amount) AS amount
FROM cost_allocs
GROUP BY LOWER(team_name)
HAVING SUM(CASE WHEN category = 'network' THEN amount ELSE 0 END) 
  > SUM(CASE WHEN category = 'ml' THEN amount ELSE 0 END)
ORDER BY amount
