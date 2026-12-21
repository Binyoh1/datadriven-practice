SELECT 
  category,
  COUNT(product_id) AS rated_products,
  ROUND(AVG(rating), 1) AS avg_rating
FROM products
WHERE rating IS NOT NULL
GROUP BY category
HAVING COUNT(product_id) >= 3
ORDER BY rated_products DESC
