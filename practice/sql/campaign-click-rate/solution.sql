SELECT 
  ad_campaign,
  ROUND(SUM(CASE WHEN clicked THEN 1 ELSE 0 END) * 100.0 / COUNT(impression_id),
  2) AS clicked_pct
FROM ad_impressions
WHERE user_id IN (
  SELECT DISTINCT user_id
  FROM page_views
)
GROUP BY ad_campaign
ORDER BY 
  clicked_pct DESC,
  ad_campaign
