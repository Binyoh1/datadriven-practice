WITH category_ranking AS (
  SELECT 
    p.category,
    SUM(t.total_amount) AS total_revenue,
    DENSE_RANK() OVER (ORDER BY SUM(t.total_amount)) AS cat_rank_asc,
    DENSE_RANK() OVER (ORDER BY SUM(t.total_amount) DESC) AS cat_rank_desc
  FROM products p
  JOIN transactions t ON p.product_id = t.product_id
  WHERE YEAR(t.transaction_date) = 2026
  GROUP BY p.category
)
SELECT 
  category,
  total_revenue
FROM category_ranking
WHERE cat_rank_asc <= 3
  OR cat_rank_desc <= 3
ORDER BY total_revenue DESC
