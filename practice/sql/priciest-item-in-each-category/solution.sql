SELECT 
  category,
  product_name,
  price
FROM (
  SELECT 
    category,
    product_name,
    price,
    MAX(price) OVER (PARTITION BY category) AS max_cat_price
  FROM products
)
WHERE price = max_cat_price
ORDER BY 
  category,
  product_name
