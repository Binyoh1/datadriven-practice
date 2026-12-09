WITH base_prices AS (
  SELECT
    product_id,
    MIN(total_amount) AS base_price
  FROM transactions
  WHERE total_amount > 0
  GROUP BY product_id
)
SELECT 
  product_id,
  base_price
FROM base_prices
WHERE base_price > (
  SELECT AVG(base_price)
  FROM base_prices
);
