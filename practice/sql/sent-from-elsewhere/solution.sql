WITH valid_users AS (
  SELECT 
    t.user_id,
    COUNT(t.transaction_id) AS purchases
  FROM transactions t
  JOIN products p ON p.product_id = t.product_id
  WHERE p.category = 'Electronics'
  GROUP BY t.user_id
  HAVING COUNT(t.transaction_id) >= 1
)
SELECT 
  COUNT(pv.view_id) * 1.0 / COUNT(DISTINCT vu.user_id) AS avg_page_views
FROM valid_users vu
JOIN page_views pv ON vu.user_id = pv.user_id
