SELECT 
  category,
  product_name,
  price
FROM products
QUALIFY RANK() OVER (
  PARTITION BY category
  ORDER BY price DESC
) = 1
ORDER BY 
  category,
  product_name
