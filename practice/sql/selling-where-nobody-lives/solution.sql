SELECT
  DISTINCT region
FROM orders
WHERE region IS NOT NULL
  AND status IN ('Shipped', 'Completed')
  AND profit > 1200;
