SELECT
  'inner_join' AS join_type,
  COUNT(*) AS row_count
FROM users u
INNER JOIN ad_impressions ad ON u.user_id = ad.user_id
UNION ALL
SELECT
  'left_join',
  COUNT(*)
FROM users u
LEFT JOIN ad_impressions ad ON u.user_id = ad.user_id
UNION ALL
SELECT
  'full_outer_join',
  COUNT(*)
FROM users u
FULL JOIN ad_impressions ad ON u.user_id = ad.user_id
