SELECT
  p.product_name,
  COUNT(t.transaction_id) AS order_count,
  SUM(t.quantity) AS units_sold
FROM products p
JOIN transactions t ON p.product_id = t.product_id
GROUP BY p.product_name
QUALIFY RANK() OVER (ORDER BY units_sold DESC) = 1
