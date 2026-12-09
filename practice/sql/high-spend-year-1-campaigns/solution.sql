SELECT
  ad_campaign,
  DATE_PART('year', CAST(impression_time AS DATE)) AS impression_year,
  COUNT(DISTINCT user_id) AS unique_users
FROM ad_impressions
GROUP BY 
  ad_campaign,
  impression_year
HAVING SUM(revenue) > 5
