WITH category_max AS (
  SELECT 
    category,
    MAX(price) AS max_price
  FROM products
  GROUP BY category
)
SELECT 
  cm.category,
  p.product_name,
  p.price
FROM products p
JOIN category_max cm ON p.category = cm.category
  AND p.price = cm.max_price
ORDER BY 
  cm.category,
  p.product_name
