WITH category_ranking AS (
  SELECT
    p.category,
    COUNT(transaction_id) AS txn_count,
    DENSE_RANK() OVER (
      ORDER BY COUNT(transaction_id) DESC
    ) AS rnk
  FROM products p
  JOIN transactions t ON p.product_id = t.product_id
  WHERE p.rating >= 3.0
  GROUP BY p.category
)
SELECT *
FROM category_ranking
WHERE rnk <= 3
