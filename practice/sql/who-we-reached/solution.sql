SELECT 
  ad_campaign,
  MONTH(impression_time) AS month,
  COALESCE(COUNT(DISTINCT user_id), 0) AS unique_users
FROM ad_impressions
GROUP BY 
  ad_campaign,
  month
ORDER BY 
  ad_campaign,
  month
