SELECT 
  p.product_id,
  p.product_name,
  p.category
FROM products p
WHERE NOT EXISTS (
  SELECT 1
  FROM transactions t
  WHERE t.product_id = p.product_id
)
