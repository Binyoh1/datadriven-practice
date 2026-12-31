SELECT 
  u.age_bucket,
  COUNT(sq.query_id) AS total_searches,
  SUM(CASE WHEN sq.clicked_result IS NOT NULL THEN 1 END) AS successful_searches,
  (
    SUM(CASE WHEN sq.clicked_result IS NOT NULL THEN 1 END) * 1.0 
    / COUNT(sq.query_id)
  ) AS success_rate
FROM users u
JOIN search_queries sq ON u.user_id = sq.user_id
  AND u.age_bucket IS NOT NULL
GROUP BY u.age_bucket
ORDER BY u.age_bucket
