SELECT
  product_name,
  price
FROM products
WHERE in_stock = 1
  AND category = 'Electronics'
QUALIFY DENSE_RANK() OVER (ORDER BY price DESC) <= 5
