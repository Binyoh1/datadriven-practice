SELECT 
  user_id,
  product_id,
  SUM(total_amount) AS total_revenue
FROM transactions
WHERE quantity >= 2
GROUP BY 
  user_id,
  product_id
ORDER BY 
  user_id,
  total_revenue DESC
