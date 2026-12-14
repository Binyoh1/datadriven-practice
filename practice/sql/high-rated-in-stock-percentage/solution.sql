SELECT 
  (
    SUM(CASE WHEN in_stock AND rating >= 4 THEN 1 ELSE 0 END) * 100.0 
    / COUNT(product_id)
  ) AS pct_in_stock_high_rated
FROM products
