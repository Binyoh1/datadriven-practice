WITH user_views AS (
  SELECT 
    user_id,
    COUNT(view_id) AS total_views
  FROM page_views
  WHERE viewed_at >= (
    SELECT MAX(viewed_at)
    FROM page_views
  ) - INTERVAL '60 days'
  GROUP BY user_id
  HAVING COUNT(view_id) > 10
),
user_no_transactions AS (
  SELECT 
    u.user_id,
    u.username,
    u.email
  FROM users u
  LEFT JOIN transactions t ON u.user_id = t.user_id
  WHERE t.user_id IS NULL
)
SELECT 
  ut.user_id,
  ut.username,
  ut.email,
  uv.total_views
FROM user_no_transactions ut
JOIN user_views uv ON ut.user_id = uv.user_id
ORDER BY 
  uv.total_views DESC,
  ut.username
