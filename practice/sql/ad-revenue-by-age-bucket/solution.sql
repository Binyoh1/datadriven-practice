SELECT 
  u.age_bucket,
  SUM(ai.revenue) AS total_revenue
FROM users u
INNER JOIN ad_impressions ai ON u.user_id = ai.user_id
  AND u.age_bucket IS NOT NULL
GROUP BY u.age_bucket
ORDER BY total_revenue DESC;
