SELECT 
  ad_campaign,
  SUM(revenue) AS click_revenue
FROM ad_impressions
WHERE user_id IS NOT NULL
  AND clicked
GROUP BY ad_campaign
HAVING SUM(revenue) > 5.0
