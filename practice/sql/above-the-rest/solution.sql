WITH catalog_summary AS (
  SELECT 
    product_name,
    category,
    price,
    AVG(price) OVER (
      ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
    ) AS catalog_avg
  FROM products
)
SELECT 
  *
FROM catalog_summary
WHERE price > catalog_avg
