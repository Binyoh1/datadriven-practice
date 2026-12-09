WITH category_ranking AS (
  SELECT
    p.category,
    p.product_name,
    SUM(t.total_amount) AS total_revenue,
    RANK() OVER (
      PARTITION BY p.category
      ORDER BY SUM(t.total_amount) DESC
    ) AS category_rank
  FROM products p
  JOIN transactions t ON p.product_id = t.product_id
  WHERE YEAR(transaction_date) = 2026
  GROUP BY 
    p.category,
    p.product_name
)
SELECT
  category,
  product_name,
  total_revenue
FROM category_ranking
WHERE category_rank = 1
ORDER BY 
  total_revenue DESC,
  category,
  product_name
