SELECT 
  p1.product_name AS product_1,
  p2.product_name AS product_2,
  p1.category,
  p1.price as price_1,
  p2.price AS price_2
FROM products p1
JOIN products p2 ON p1.category = p2.category
  AND p1.product_id < p2.product_id
  AND (p1.price * 2) <= p2.price
