SELECT 
  ad_campaign,
  COUNT(impression_id) AS total_impressions,
  ROUND(
    SUM(CASE WHEN clicked = 1 THEN 1 END) * 100.0 / COUNT(impression_id),
    2
  ) AS clicked_pct,
  ROUND(
    SUM(CASE WHEN clicked = 0 THEN 1 END) * 100.0 / COUNT(impression_id),
    2
  ) AS not_clicked_pct
FROM ad_impressions
GROUP BY ad_campaign
ORDER BY ad_campaign
