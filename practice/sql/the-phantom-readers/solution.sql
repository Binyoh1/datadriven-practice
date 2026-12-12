SELECT 
  u.user_id,
  u.username,
  u.email,
  COUNT(pv.view_id) AS total_views
FROM users u
JOIN page_views pv ON u.user_id = pv.user_id
  AND pv.viewed_at >= CURRENT_DATE() - INTERVAL '60 days'
LEFT JOIN transactions t on u.user_id = t.user_id
WHERE t.user_id IS NULL
GROUP BY 
  u.user_id,
  u.username,
  u.email
HAVING COUNT(pv.view_id) > 10
ORDER BY 
  total_views DESC,
  u.username
