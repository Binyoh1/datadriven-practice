SELECT 
  u.username,
  SUM(ai.revenue) AS total_revenue
FROM users u
JOIN ad_impressions ai ON u.user_id = ai.user_id
WHERE clicked
GROUP BY u.username
ORDER BY total_revenue DESC
