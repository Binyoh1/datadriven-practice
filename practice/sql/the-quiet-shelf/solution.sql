SELECT 
  p.product_id,
  p.product_name,
  p.category
FROM products p
LEFT JOIN transactions t ON p.product_id = t.product_id
WHERE t.product_id IS NULL
