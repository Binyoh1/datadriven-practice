SELECT
  p.category,
  p.product_name,
  SUM(t.total_amount) AS product_revenue
FROM products p
JOIN transactions t ON p.product_id = t.product_id
GROUP BY
  p.category,
  p.product_name
QUALIFY RANK() OVER (
  PARTITION BY category
  ORDER BY product_revenue DESC
) = 1
