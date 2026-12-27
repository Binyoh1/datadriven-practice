SELECT 
  category,
  COUNT(product_id) AS unpriced_products,
  AVG(rating) AS avg_rating
FROM products
WHERE price IS NULL
GROUP BY category
