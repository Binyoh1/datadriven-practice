SELECT
  product_name,
  category,
  price,
  AVG(price) OVER (PARTITION BY category) AS avg_price
FROM products
QUALIFY price > avg_price
