SELECT 
  category,
  product_name,
  price
FROM (
  SELECT 
    category,
    product_name,
    price,
    RANK() OVER (
      PARTITION BY category
      ORDER BY price DESC
    ) AS product_rank
  FROM products
)
WHERE product_rank = 1
ORDER BY 
  category,
  product_name
