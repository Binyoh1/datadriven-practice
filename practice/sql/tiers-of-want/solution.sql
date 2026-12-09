WITH cat_user_summary AS (
  SELECT
    p.category,
    t.user_id,
    CASE
      WHEN AVG(t.total_amount) > 500 THEN 'High'
      WHEN AVG(t.total_amount) >= 200 THEN 'Medium'
      ELSE 'Low'
    END AS segment,
    COUNT(t.transaction_id) AS num_transactions,
    SUM(total_amount) AS total_sales,
    AVG(total_amount) AS basket_size
  FROM products p
  JOIN transactions t ON p.product_id = t.product_id
  GROUP BY 
    p.category,
    t.user_id
)
SELECT
  category,
  segment,
  COUNT(user_id) AS unique_users,
  SUM(num_transactions) AS total_transactions,
  SUM(total_sales) AS total_sales,
  AVG(basket_size) AS avg_basket_size
FROM cat_user_summary
GROUP BY 
  category,
  segment
