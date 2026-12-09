WITH cat_users AS (
SELECT
  p.category,
  t.user_id
FROM products p
JOIN transactions t ON p.product_id = t.product_id
)
SELECT 
  cu1.category,
  cu1.user_id AS user1,
  cu2.user_id AS user2,
  COUNT(*) AS shared_categories
FROM cat_users cu1
JOIN cat_users cu2 ON cu1.category = cu2.category
  AND cu1.user_id < cu2.user_id
GROUP BY 
  cu1.category,
  cu1.user_id,
  cu2.user_id
