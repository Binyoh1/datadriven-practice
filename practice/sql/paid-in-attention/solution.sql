WITH user_transactions AS (
  SELECT 
    u.user_id,
    SUM(COALESCE(t.total_amount, 0)) AS total_spend
  FROM users u
  LEFT JOIN transactions t ON u.user_id = t.user_id
  GROUP BY u.user_id
),
user_ad_impressions AS (
  SELECT 
    u.user_id,
    SUM(COALESCE(a.revenue, 0)) AS ad_revenue
  FROM users u
  LEFT JOIN ad_impressions a ON u.user_id = a.user_id
  GROUP BY u.user_id
)
SELECT 
  u.account_status,
  AVG(ut.total_spend + ua.ad_revenue) AS avg_total_value
FROM users u
LEFT JOIN user_transactions ut ON u.user_id = ut.user_id
LEFT JOIN user_ad_impressions ua ON u.user_id = ua.user_id
GROUP BY u.account_status;
