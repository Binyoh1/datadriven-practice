SELECT 
  ad_campaign,
  SUM(CASE WHEN clicked THEN 1 ELSE 0 END) AS total_clicks,
  MAX(revenue) AS max_impression_revenue
FROM ad_impressions
GROUP BY ad_campaign
HAVING SUM(CASE WHEN clicked THEN 1 ELSE 0 END) > 0
ORDER BY total_clicks DESC
