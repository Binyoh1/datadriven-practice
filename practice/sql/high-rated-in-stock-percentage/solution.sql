SELECT 
  ROUND(
    AVG(CASE WHEN in_stock AND rating >= 4 THEN 1.0 ELSE 0.0 END) * 100,
    2
  ) AS pct_in_stock_high_rated
FROM products
