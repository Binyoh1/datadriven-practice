SELECT 
  category,
  LEFT(period, 4) AS year,
  SUM(amount) AS total_amount,
  COALESCE(SUM(CASE WHEN region = 'us-east-1' THEN amount END), 0) AS us_east_spend,
  COUNT(alloc_id) AS entry_count
FROM cost_allocs
WHERE LEFT(period, 4) IN (
  SELECT DISTINCT LEFT(period, 4) AS year
  FROM cost_allocs
  ORDER BY year DESC
  OFFSET 1
  LIMIT 2
)
GROUP BY 
  category,
  year
ORDER BY entry_count DESC
