SELECT
  u.username,
  t.total_amount
FROM transactions t
JOIN users u ON t.user_id = u.user_id
WHERE YEAR(t.transaction_date) = 2026
  AND NOT EXISTS (
    SELECT 1
    FROM page_views pv
    WHERE pv.user_id = u.user_id
  )
ORDER BY t.total_amount
